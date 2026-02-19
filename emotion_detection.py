import cv2
import numpy as np
import time
from collections import Counter
from keras.models import load_model

model_path = "models/fer_model.hdf5"
model = load_model(model_path, compile=False)

face_classifier = cv2.CascadeClassifier("haarcascade/haarcascade_frontalface_default.xml")

emotion_labels = ["angry", "disgust", "fear", "happy", "sad", "surprise", "neutral"]


def get_face_emotion_stable(latest_frame, duration_sec=1.5):

    collected = []
    start = time.time()

    while True:

        if latest_frame is None:
            time.sleep(0.01)
            continue

        frame = latest_frame.copy()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

       
        faces = face_classifier.detectMultiScale(gray, 1.1, 4)

        if len(faces) > 0:
            
            faces = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)
            (x, y, w, h) = faces[0]

            roi = gray[y:y+h, x:x+w]

          
            roi = cv2.resize(roi, (64, 64))

            roi = roi.astype("float32") / 255.0

            
            roi = np.expand_dims(roi, axis=-1)
            roi = np.expand_dims(roi, axis=0)

            preds = model.predict(roi, verbose=0)[0]
            emotion = emotion_labels[int(np.argmax(preds))]
            collected.append(emotion)

       
        time.sleep(0.02)

        if time.time() - start >= duration_sec:
            break

    if len(collected) == 0:
        return "neutral"

    return Counter(collected).most_common(1)[0][0]
