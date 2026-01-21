# Camouflage-Low-Contrast-Target-Detection-System

## Overview

This project implements a **Camouflage and Low-Contrast Target Detection** system using computer vision techniques in Python.
It is designed to detect hidden or low-visibility targets in real time from multiple video sources and present results in an operator-friendly, decision-support format.

The system is suitable for **surveillance, border security, defense research, and low-visibility monitoring scenarios**.

---

## Key Capabilities

* Live detection and highlighting of camouflaged or low-contrast targets
* Works with:

  * Laptop camera
  * IP camera (RTSP/HTTP)
  * Offline video file from the same folder
* Adaptive contrast enhancement for difficult environments
* Motion residue detection for slow or micro movements
* Texture anomaly detection to disrupt camouflage
* Confidence-weighted bounding boxes
* Threat labeling: Suspicious, Probable, Confirmed
* Operator feedback options (confirm threat / false alarm)
* Mission readiness status bar on screen
* Video recording saved date-wise
* Excel report generated automatically with detection details

---

## Smart On-Screen Features

* Adaptive Contrast Intelligence (automatic contrast optimization)
* Camouflage disruption overlay using texture inconsistencies
* Motion history trails to expose slow or hidden movement
* AI explainability text indicating why a target was flagged
* Environment and model status indicator
* Mission readiness dashboard with live metrics

---

## Project Structure

```
project_folder/
│
├── Camouflage & Target Detection.py                  # Main detection script
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── YYYY-MM-DD/              # Auto-created output folder
    ├── camouflage_detection_HH-MM-SS.avi
    └── detection_report.xlsx
```

---

## Requirements

* Python 3.8 or higher
* Webcam (for live testing)
* Optional: IP camera or video file

### Python Libraries

```
opencv-python
numpy
pandas
openpyxl
```

Install dependencies using:

```
pip install -r requirements.txt
```

---

## How to Run

1. Place the script and video file (if any) in the same folder
2. Run the script:

   ```
   python main.py
   ```
3. A popup will appear asking for input source:

   * Press `1` for Laptop Camera
   * Press `2` for IP Camera
   * Press `3` for Video File
4. Detection will start automatically

---

## Controls During Runtime

* `Q` : Quit the application
* `C` : Confirm threat (operator feedback)
* `F` : Mark false alarm (operator feedback)

---

## Output Details

* **Video Recording**

  * Saved automatically in a date-wise folder
  * Filename includes timestamp
* **Excel Report**

  * Date and time of detection
  * Target ID
  * Confidence score
  * Area and status

---

## Use Cases

* Border and perimeter surveillance
* Camouflage and concealment detection
* Night or low-visibility monitoring
* Defense and security research demos
* AI-assisted operator decision support

---

## Future Enhancements

* YOLO or transformer-based deep learning models
* Thermal and optical sensor fusion
* Persistent target re-identification
* Zone-based intrusion logic
* Advanced confidence and threat scoring

---

## Author

Code by **Kajal Dadas**
Contact: **[kajaldadas149@gmail.com](mailto:kajaldadas149@gmail.com)**
For advanced AI, surveillance, and computer vision projects.
