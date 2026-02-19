import subprocess
import time

print("🚀 Starting Face + Voice + Fusion System")

# Run each file in a separate process
face_process = subprocess.Popen(["python", "emotion_detection.py"])
voice_process = subprocess.Popen(["python", "text_from_voice_to_emotion.py"])

# Delay so they start first
time.sleep(2)

fusion_process = subprocess.Popen(["python", "main_fusion.py"])

print("✔ All systems running.\nClose this window to stop everything.")
