"""
steganography.py
LSB (Least Significant Bit) steganography detect karo.
Chi-square attack + visual LSB analysis.
"""

import numpy as np
from PIL import Image
from scipy.stats import chisquare
from typing import Tuple


CHI_THRESHOLD = 0.05 # p-value < 0.05 → suspicious
LSB_STD_THRESHOLD = 40  # High LSB variance → data hidden


def detect_lsb_steganography(img: Image.Image) -> Tuple[bool, float, str]:
    """
    Executes a Chi-Square statistical test on LSB bitplanes to detect non-natural
    pixel distributions indicative of hidden data payloads.

    Theory:
        In a clean image, LSBs are roughly random but follow natural image statistics.
        Steganographic data tends to make LSBs either too uniform or too random,
        deviating from natural patterns.

    Returns:
        is_suspicious: bool - True if steganography is suspected.
        confidence: float 0–1 - Confidence level of the detection.
        details: string description - Detailed findings.
    """
    arr = np.array(img.convert("RGB"), dtype=np.uint8)

    # Perform chi-square test for each color channel
    results = []
    for channel_idx, channel_name in enumerate(["R", "G", "B"]):
        channel = arr[:, :, channel_idx].flatten()
        lsb     = channel & 1   # Extract LSB (bitwise AND with 1)

        # Expected: binomial distribution (50/50 if uniform)
        observed_0 = np.sum(lsb == 0)
        observed_1 = np.sum(lsb == 1)
        expected   = len(lsb) / 2

        chi_stat, p_val = chisquare([observed_0, observed_1],
                                    f_exp=[expected, expected])
        results.append({
            "channel": channel_name,
            "p_value": p_val,
            "ratio":   observed_1 / (observed_0 + 1e-8)
        })

    # Aggregate decision
    avg_p = np.mean([r["p_value"] for r in results])
    # LSB standard deviation
    lsb_all  = (arr & 1).flatten()
    lsb_std  = np.std(lsb_all.astype(np.float32)) * 100

    is_suspicious = (avg_p < CHI_THRESHOLD) or (lsb_std > LSB_STD_THRESHOLD)
    confidence    = 1.0 - min(avg_p, 1.0)

    details = (
        f"Chi-sq avg p-value: {avg_p:.4f} | "
        f"LSB std: {lsb_std:.2f} | "
        f"{'SUSPICIOUS - possible hidden data' if is_suspicious else 'NORMAL'}"
    )

    return is_suspicious, round(confidence, 3), details


def visualize_lsb(img: Image.Image, plane: int = 0) -> Image.Image:
    """
    Visualizes specific LSB planes to expose underlying bit-level patterns.
    Visible patterns can be a sign of steganography.
    """
    arr = np.array(img.convert("RGB"), dtype=np.uint8)
    lsb_plane = (arr & 1) * 255   # 0 or 255
    return Image.fromarray(lsb_plane.astype(np.uint8))