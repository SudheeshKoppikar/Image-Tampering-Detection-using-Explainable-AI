"""
trufor_inference.py
TruFor model se tampered region heatmap generate karo.
TruFor pre-trained weights use karo (fine-tuning ki zaroorat nahi).

Setup:
    git clone https://github.com/grip-unina/TruFor
    pip install -r TruFor/requirements.txt
    Download weights: trufor.pth.tar → models/trufor/
"""

import torch
import numpy as np
from PIL import Image
import cv2
from typing import Tuple

# TruFor repo path (clone karo ya add to sys.path)
import sys
sys.path.insert(0, "TruFor")

TRUFOR_WEIGHTS = "models/trufor/trufor.pth.tar"
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def load_trufor_model():
    """TruFor model load karo."""
    try:
        # TruFor ka model loading (repo-specific imports)
        from test_docker import trufor_test
        return "trufor_ready"
    except ImportError:
        return None


def run_trufor(img: Image.Image) -> Tuple[np.ndarray, np.ndarray, float]:
    """
    TruFor inference chalao.

    Returns:
        heatmap: numpy array [H,W] — tampered region probability (0–1)
        reliability_map: numpy array [H,W] — confidence map
        global_score: float — overall tampering score (0–1)
    """
    try:
        # TruFor ke actual inference code ko call karo
        # (ye TruFor repo ke structure pe depend karta hai)
        from test_docker import run_inference_on_image

        result = run_inference_on_image(
            img_path=None,
            pil_image=img,
            weights_path=TRUFOR_WEIGHTS,
            device=DEVICE
        )
        heatmap         = result["detection_map"]     # [H,W] float32
        reliability_map = result["reliability_map"]   # [H,W] float32
        global_score    = float(result["score"])

        return heatmap, reliability_map, global_score

    except Exception as e:
        print(f"TruFor error: {e}. Using fallback.")
        return _trufor_fallback(img)


def _trufor_fallback(img: Image.Image) -> Tuple[np.ndarray, np.ndarray, float]:
    """
    TruFor unavailable hone pe ELA-based fallback use karo.
    Yeh dummy heatmap generate karta hai — production mein TruFor use karo.
    """
    from forensics import compute_ela

    ela_img, anomaly_score, _ = compute_ela(img)
    ela_arr  = np.array(ela_img.convert("L"), dtype=np.float32) / 255.0
    # Smooth karo
    smooth   = cv2.GaussianBlur(ela_arr, (21, 21), 0)
    reliability = np.ones_like(smooth) * 0.5  # Low confidence (fallback)
    global_score = float(smooth.mean() * 2)   # Rough estimate

    return smooth, reliability, min(global_score, 1.0)


def heatmap_to_image(heatmap: np.ndarray,
                     original_size: tuple,
                     colormap=cv2.COLORMAP_INFERNO) -> Image.Image:
    """
    Heatmap array ko colored PIL Image mein convert karo.
    Args:
        original_size: (width, height) tuple
    """
    # 0–1 range ko 0–255 mein scale karo
    h_norm  = np.clip(heatmap, 0, 1)
    h_uint8 = (h_norm * 255).astype(np.uint8)
    h_resized = cv2.resize(h_uint8, original_size)
    colored   = cv2.applyColorMap(h_resized, colormap)
    colored   = cv2.cvtColor(colored, cv2.COLOR_BGR2RGB)
    return Image.fromarray(colored)