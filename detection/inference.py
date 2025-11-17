import cv2
import numpy as np

# Load pre-trained cascades
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
mask_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")  # dummy for demo

def predict_label(bgr_frame):
    gray = cv2.cvtColor(bgr_frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    if len(faces) == 0:
        return "no_face", 0.0

    # For demo, assume mask = if mouth is not visible
    # (simple logic; you can improve)
    (x, y, w, h) = faces[0]
    face_roi = gray[y:y+h, x:x+w]

    mouth = mask_cascade.detectMultiScale(face_roi, 1.7, 20)

    if len(mouth) == 0:
        return "mask", 0.70  # dummy confidence
    else:
        return "no_mask", 0.85
