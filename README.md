\# Image Tampering Detection using Explainable AI



\*\*ForensicAI — Image Tampering Detection and Forensic Analysis using Deep Learning, Explainable AI and Computer Vision.\*\*



\## Overview



ForensicAI is an image forensic analysis application developed to identify potential image manipulation and assess the integrity of digital evidence.



The system combines deep learning-based classification, explainable artificial intelligence, image forensic techniques, metadata inspection and statistical analysis to generate a composite risk assessment and an automated PDF forensic report.



The application provides an interactive Streamlit dashboard for evidence submission, forensic examination, visualization and report generation.



\## Key Features



\- Image tampering classification using EfficientNet-B4

\- Grad-CAM visualization for explainable AI

\- Error Level Analysis (ELA)

\- Approximate tampered region localization

\- Optional TruFor integration

\- EXIF metadata extraction and anomaly detection

\- LSB-based steganography analysis

\- MD5 and SHA-256 hash generation

\- Composite forensic risk scoring

\- Authentic, Suspicious and Tampered verdict categories

\- Automated PDF forensic report generation

\- Interactive Streamlit dashboard



\## Technology Stack



| Category | Technology |

|---|---|

| Programming Language | Python |

| Deep Learning | PyTorch, Torchvision |

| Model Architecture | EfficientNet-B4 |

| Explainable AI | Grad-CAM |

| Computer Vision | OpenCV, Pillow |

| Scientific Computing | NumPy, SciPy |

| Model Evaluation | Scikit-learn |

| User Interface | Streamlit |

| Report Generation | ReportLab |

| Version Control | Git and GitHub |



\## System Workflow



```mermaid

flowchart TD

&#x20;   A\[Image Upload] --> B\[Image Preprocessing]

&#x20;   B --> C\[EfficientNet-B4 Classification]

&#x20;   B --> D\[Error Level Analysis]

&#x20;   B --> E\[Metadata Analysis]

&#x20;   B --> F\[Steganography Analysis]

&#x20;   B --> G\[Cryptographic Hashing]

&#x20;   C --> H\[Grad-CAM Visualization]

&#x20;   D --> I\[Localization Heatmap]

&#x20;   C --> J\[Composite Risk Scoring]

&#x20;   D --> J

&#x20;   E --> J

&#x20;   F --> J

&#x20;   I --> J

&#x20;   J --> K\[System Verdict]

&#x20;   K --> L\[Streamlit Dashboard]

&#x20;   H --> L

&#x20;   I --> L

&#x20;   G --> L

&#x20;   L --> M\[PDF Forensic Report]

```



\## Model Architecture



The project uses a customized EfficientNet-B4 architecture for binary image classification.



The classification head is adapted to distinguish between real and fake images.



Grad-CAM is used to visualize image regions that influence the model's classification decisions, providing interpretability alongside the prediction.



\## Model Performance



The following table presents five recorded epochs from the EfficientNet-B4 model's training history.



| Epoch | Training Accuracy | Validation Accuracy | Validation AUC |

|---|---:|---:|---:|

| 1 | 77.69% | 75.13% | 0.8462 |

| 2 | 83.73% | 79.68% | 0.8825 |

| 3 | 86.30% | 80.09% | 0.8896 |

| 4 | 87.66% | 80.77% | 0.8942 |

| 5 | 88.28% | 80.34% | 0.8948 |



\### Performance Highlights



\- Highest recorded training accuracy: \*\*88.28%\*\*

\- Highest recorded validation accuracy: \*\*80.77%\*\*

\- Highest recorded validation AUC: \*\*0.8948\*\*

\- Lowest recorded validation loss: \*\*0.4104\*\*

\- Recorded training epochs: \*\*5\*\*



These metrics are obtained from the recorded training history and do not represent independent test-set performance or the accuracy of the complete forensic assessment system.



\## Project Structure



```text

Image-Tampering-Detection-using-Explainable-AI/

│

├── models/

│   └── training\_history.json

│

├── src/

│   ├── app.py

│   ├── main.py

│   ├── forensics.py

│   ├── metadata.py

│   ├── model\_inference.py

│   ├── report\_gen.py

│   ├── scoring.py

│   ├── steganography.py

│   └── trufor\_inference.py

│

├── train/

│   ├── merge\_datasets.py

│   └── train\_model.py

│

├── requirements.txt

├── .gitignore

└── README.md

```



\## Module Description



| Module | Functionality |

|---|---|

| app.py | Streamlit dashboard and user interaction |

| main.py | Coordinates the forensic analysis pipeline |

| model\_inference.py | EfficientNet-B4 inference and Grad-CAM visualization |

| forensics.py | Error Level Analysis and image forensic processing |

| metadata.py | Metadata extraction, anomaly detection and hashing |

| steganography.py | Statistical LSB-based steganography analysis |

| scoring.py | Composite risk score and verdict generation |

| trufor\_inference.py | Optional TruFor integration and ELA-based fallback |

| report\_gen.py | Automated PDF forensic report generation |

| merge\_datasets.py | Dataset preparation and organization |

| train\_model.py | Model training and checkpoint generation |

| training\_history.json | Recorded model training and validation metrics |



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/SudheeshKoppikar/Image-Tampering-Detection-using-Explainable-AI.git

```



```bash

cd Image-Tampering-Detection-using-Explainable-AI

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



\### 3. Activate the virtual environment



Windows:



```bash

.venv\\Scripts\\activate

```



Linux/macOS:



```bash

source .venv/bin/activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Prepare the model weights



The trained model checkpoint is intentionally excluded from this public repository because its redistribution permissions have not been fully verified.



To execute the complete application, a compatible trained EfficientNet-B4 checkpoint must be generated or obtained with appropriate usage permissions.



The expected checkpoint location is:



```text

models/efficientnet\_b4\_best.pth

```



Dataset preparation and model training scripts are provided in the `train` directory.



Reproducing model training requires obtaining the appropriate datasets, configuring the dataset directory structure and satisfying the relevant licensing conditions.



The recorded training history is included for reference.



\### 6. Run the application



After placing a compatible trained checkpoint in the expected location, execute:



```bash

python -m streamlit run src/app.py

```



Open the following address in your browser:



```text

http://localhost:8501

```



The complete inference pipeline cannot run using the public repository alone without compatible model weights.



\## Supported Image Formats



\- JPG

\- JPEG

\- PNG

\- WEBP

\- BMP



\## Forensic Report



The application generates a downloadable PDF report containing:



\- Evidence identification

\- Image attributes

\- Cryptographic hashes

\- Classification results

\- Metadata findings

\- Error Level Analysis

\- Grad-CAM visualization

\- Localization heatmaps

\- Steganography findings

\- Composite risk assessment

\- System verdict



The generated report is an automated analytical output and is not a certified forensic examination.



\## TruFor Integration



The project includes an optional integration module for TruFor, an external image forgery detection and localization framework.



When TruFor inference is unavailable or fails, the application uses an ELA-based fallback to generate an approximate localization heatmap.



The fallback is not equivalent to an actual TruFor neural network prediction.



The external TruFor repository and its pretrained weights are not bundled with this project.



Original repository:



https://github.com/grip-unina/TruFor



Additional setup and repository-specific integration changes may be required to enable actual TruFor inference. Native TruFor integration has not been fully validated.



\## Dataset and Model Availability



The original training datasets, raw images, processed datasets and trained model checkpoint are excluded from this public repository.



This repository provides:



\- Application source code

\- Image forensic analysis modules

\- Dataset preparation scripts

\- Model training scripts

\- Recorded training history

\- Project documentation



The original dataset provenance and model redistribution permissions have not been fully verified.



The repository is intended to showcase the project's architecture, implementation and recorded experimental results.



\## Limitations



\- Model predictions are probabilistic and may contain classification errors.

\- Performance may vary across different image sources and manipulation techniques.

\- Grad-CAM highlights regions influencing model decisions and does not independently prove tampering.

\- ELA-based localization is an approximation when TruFor is unavailable.

\- Statistical steganography analysis may produce false positives.

\- Metadata anomalies do not necessarily indicate image manipulation.

\- Cryptographic hashes identify file contents but do not independently establish authenticity.

\- The generated PDF is an automated analytical report, not a certified forensic examination.

\- Report wording and fallback labeling require further refinement.

\- Independent test-set performance and fresh-environment installation have not been fully verified.

\- Compatible trained model weights are required to execute the complete application.



\## Future Enhancements



\- Improve model generalization and classification accuracy.

\- Expand training and evaluation datasets.

\- Improve consistency between training and inference preprocessing.

\- Complete and validate native TruFor integration.

\- Improve tampered region localization.

\- Refine composite forensic risk scoring.

\- Reduce steganography false positives.

\- Improve forensic report consistency and evidence tracking.

\- Implement comprehensive automated testing.



\## Acknowledgements



This project acknowledges the researchers and developers behind:



\- EfficientNet

\- EfficientNet-PyTorch

\- Grad-CAM

\- TruFor

\- PyTorch

\- OpenCV

\- Streamlit

\- ReportLab



Relevant external repositories:



\- \[EfficientNet-PyTorch](https://github.com/lukemelas/EfficientNet-PyTorch)

\- \[TruFor](https://github.com/grip-unina/TruFor)



Third-party frameworks, source code, datasets and pretrained models remain subject to their respective licenses and usage conditions.



\## Academic Project



Developed as a Computer Science Engineering mini-project exploring the application of deep learning, explainable artificial intelligence, computer vision and image forensic techniques to image integrity analysis.



\## Disclaimer



This project is intended for academic, research and educational purposes.



Its predictions, risk scores, visualizations and generated reports should be treated as decision-support indicators rather than conclusive evidence of image authenticity or manipulation.



Independent verification and professional forensic examination are recommended for critical applications.



