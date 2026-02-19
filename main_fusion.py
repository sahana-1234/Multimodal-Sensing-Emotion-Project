from emotion_detection import get_face_emotion_visible
from text_from_voice_to_emotion import get_text_emotion_stable
from fusion_face_text import fuse_emotions
from emotion_music_player import play_music_for_emotion
import time

print("🔥 Multimodal Emotion Fusion + Music Recommendation Running...")

last_update_time = time.time()
last_final_emotion = "neutral"

while True:

    print("\n📷 Detecting face emotion...")
    face = get_face_emotion_visible()

    print("\n🎤 Detecting speech emotion...")
    voice = get_text_emotion_stable()

    print("\n🔄 Fusing emotions...")
    final, last_update_time = fuse_emotions(
        face, voice, last_update_time, last_final_emotion
    )

    last_final_emotion = final
    print(f"🎯 FINAL FUSED EMOTION → {final}")

    print("🎧 Opening YouTube...")
    play_music_for_emotion(final)

    print("⏳ Next cycle starts in 5 seconds...")
    time.sleep(5)
