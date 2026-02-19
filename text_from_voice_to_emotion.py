import time
import speech_recognition as sr
from transformers import pipeline
from collections import Counter



emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=1
)


def get_text_emotion_stable(max_duration=1.5):
    """
    Records speech once and returns stable emotion.
    """

    recognizer = sr.Recognizer()

    print("\n🟡 Speak now... listening")

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=3, phrase_time_limit=max_duration)

        text = recognizer.recognize_google(audio)
        print("🗣️ You said:", text)

        result = emotion_classifier(text)
        emotion = result[0][0]["label"].lower()

        print("❤️ Stable Text Emotion:", emotion)
        return emotion

    except Exception:
        print("⚠ No clear speech → using neutral")
        return "neutral"
