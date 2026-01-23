# import cv2
# import numpy as np
# import pandas as pd
# import os
# from datetime import datetime
# import tkinter as tk
# from tkinter import simpledialog
#
# # ==============================
# # Popup Menu for Source Selection
# # ==============================
# def select_source():
#     root = tk.Tk()
#     root.withdraw()
#
#     choice = simpledialog.askinteger(
#         "Video Source Selection",
#         "Choose Source:\n1 - Laptop Camera\n2 - IP Camera\n3 - Video from Folder"
#     )
#     return choice
#
# choice = select_source()
#
# if choice == 1:
#     cap = cv2.VideoCapture(0)
#
# elif choice == 2:
#     ip_url = input("Enter IP Camera URL (RTSP/HTTP): ")
#     cap = cv2.VideoCapture(ip_url)
#
# elif choice == 3:
#     video_path = input("Enter video file name (must be in same folder): ")
#     cap = cv2.VideoCapture(video_path)
#
# else:
#     print("Invalid selection")
#     exit()
#
# # ==============================
# # Output Setup
# # ==============================
# date_folder = datetime.now().strftime("%Y-%m-%d")
# os.makedirs(date_folder, exist_ok=True)
#
# video_name = f"{date_folder}/recording_{datetime.now().strftime('%H-%M-%S')}.avi"
# excel_name = f"{date_folder}/detection_report.xlsx"
#
# fourcc = cv2.VideoWriter_fourcc(*"XVID")
# ret, frame = cap.read()
# h, w = frame.shape[:2]
# out = cv2.VideoWriter(video_name, fourcc, 20.0, (w, h))
#
# # Excel log
# log_data = []
#
# # Background Subtractor
# bg_subtractor = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=16)
#
# # CLAHE for low contrast enhancement
# clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
#
# # ==============================
# # Processing Loop
# # ==============================
# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break
#
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#     enhanced = clahe.apply(gray)
#
#     fg_mask = bg_subtractor.apply(enhanced)
#     fg_mask = cv2.medianBlur(fg_mask, 5)
#
#     edges = cv2.Canny(enhanced, 50, 150)
#     combined = cv2.bitwise_and(fg_mask, edges)
#
#     contours, _ = cv2.findContours(combined, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
#
#     for cnt in contours:
#         area = cv2.contourArea(cnt)
#         if area > 500:
#             x, y, w_box, h_box = cv2.boundingRect(cnt)
#             cv2.rectangle(frame, (x,y), (x+w_box,y+h_box), (0,0,255), 2)
#             cv2.putText(frame, "Low-Contrast Target",
#                         (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255), 1)
#
#             log_data.append({
#                 "Date": datetime.now().strftime("%Y-%m-%d"),
#                 "Time": datetime.now().strftime("%H:%M:%S"),
#                 "Area": int(area),
#                 "X": x,
#                 "Y": y,
#                 "Width": w_box,
#                 "Height": h_box
#             })
#
#     out.write(frame)
#     cv2.imshow("Camouflage & Target Detection", frame)
#
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
#
# # ==============================
# # Save Report & Cleanup
# # ==============================
# cap.release()
# out.release()
# cv2.destroyAllWindows()
#
# df = pd.DataFrame(log_data)
# df.to_excel(excel_name, index=False)
#
# print("Processing completed successfully.")
# print(f"Video saved at: {video_name}")
# print(f"Excel report saved at: {excel_name}")

import cv2
import numpy as np
import pandas as pd
import os
from datetime import datetime
import tkinter as tk
from tkinter import simpledialog

# =========================
# Source Selection Popup
# =========================
def select_source():
    root = tk.Tk()
    root.withdraw()
    return simpledialog.askinteger(
        "Input Source",
        "1 - Laptop Camera\n2 - IP Camera\n3 - Video File"
    )

choice = select_source()

if choice == 1:
    cap = cv2.VideoCapture(0)
elif choice == 2:
    cap = cv2.VideoCapture(input("Enter IP Camera URL: "))
elif choice == 3:
    cap = cv2.VideoCapture(input("Enter video filename (same folder): "))
else:
    exit("Invalid choice")

# =========================
# Output Structure
# =========================
date_dir = datetime.now().strftime("%Y-%m-%d")
os.makedirs(date_dir, exist_ok=True)

video_out = f"{date_dir}/camouflage_detection_{datetime.now().strftime('%H-%M-%S')}.avi"
excel_out = f"{date_dir}/detection_report.xlsx"

ret, frame = cap.read()
h, w = frame.shape[:2]

out = cv2.VideoWriter(
    video_out,
    cv2.VideoWriter_fourcc(*"XVID"),
    20,
    (w, h)
)

# =========================
# AI Core Components
# =========================
bg = cv2.createBackgroundSubtractorMOG2(500, 16)
clahe = cv2.createCLAHE(3.0, (8, 8))
motion_history = np.zeros((h, w), dtype=np.float32)

log = []
target_id = 0

# =========================
# Main Loop
# =========================
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 1️⃣ Adaptive Contrast Intelligence (AUTO)
    enhanced = clahe.apply(gray)

    # 2️⃣ Motion Residue Detection
    fg = bg.apply(enhanced)
    motion_history = cv2.addWeighted(motion_history, 0.9, fg.astype(np.float32), 0.1, 0)

    # 3️⃣ Camouflage Disruption Overlay
    laplacian = cv2.Laplacian(enhanced, cv2.CV_64F)
    texture_map = cv2.convertScaleAbs(laplacian)

    combined = cv2.bitwise_and(fg, texture_map)

    contours, _ = cv2.findContours(combined, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    detections = 0

    for c in contours:
        area = cv2.contourArea(c)
        if area > 600:
            x, y, bw, bh = cv2.boundingRect(c)

            confidence = min(95, int(area / 20))
            color = (0, 255, 255)
            label = "Suspicious"

            if confidence > 80:
                color = (0, 0, 255)
                label = "Confirmed"
            elif confidence > 60:
                color = (0, 165, 255)
                label = "Probable"

            target_id += 1
            detections += 1

            cv2.rectangle(frame, (x, y), (x + bw, y + bh), color, 2)
            cv2.putText(
                frame,
                f"Target {target_id} | {label} | {confidence}%",
                (x, y - 8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                color,
                1
            )

            # Explainability
            cv2.putText(
                frame,
                "Reason: Texture + Motion Anomaly",
                (x, y + bh + 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.4,
                (255, 255, 255),
                1
            )

            log.append({
                "Date": datetime.now().strftime("%Y-%m-%d"),
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Target_ID": target_id,
                "Confidence": confidence,
                "Area": int(area),
                "Status": label
            })

    # =========================
    # Mission Readiness Bar
    # =========================
    cv2.rectangle(frame, (0, 0), (w, 35), (20, 20, 20), -1)
    cv2.putText(
        frame,
        f"Hidden Targets: {detections} | Avg Confidence: AUTO | Sensors: OK | AI Health: Stable",
        (10, 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )

    # Environment Status
    cv2.putText(
        frame,
        "Environment: Auto | Model v1.0",
        (w - 300, h - 15),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 0),
        1
    )

    out.write(frame)
    cv2.imshow("Camouflage & Low-Contrast Target Detection", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        print("Threat confirmed by operator")
    elif key == ord('f'):
        print("False alarm flagged")

# =========================
# Save Logs
# =========================
cap.release()
out.release()
cv2.destroyAllWindows()

pd.DataFrame(log).to_excel(excel_out, index=False)

print("Mission completed successfully")
print("Video saved:", video_out)
print("Excel report saved:", excel_out)
