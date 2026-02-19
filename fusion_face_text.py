# fusion.py
import time


EMOTION_UPDATE_GAP = 0.3   


def normalize(emotion):
    """Convert emotion to lowercase and fix naming variations."""
    if not emotion:
        return None
    return emotion.strip().lower()


def fuse_emotions(face_emotion, voice_emotion, last_update_time, last_final_emotion):
    """
    Fusion logic between face + voice emotion.
    Returns:
        final_emotion, new_update_time
    """

    now = time.time()

   
    if now - last_update_time < EMOTION_UPDATE_GAP:
        return last_final_emotion, last_update_time

   
    face = normalize(face_emotion)
    voice = normalize(voice_emotion)

 
    if not face and not voice:
        return last_final_emotion, last_update_time

    
    if face and not voice:
        return face, now
    if voice and not face:
        return voice, now

    
    if face == voice:
        return face, now

    
    priority = {
        "angry": 4,
        "fear": 4,
        "sad": 3,
        "disgust": 2,
        "surprise": 1,
        "happy": 0,
        "neutral": 0
    }

    face_score = priority.get(face, 0)
    voice_score = priority.get(voice, 0)

    if voice_score > face_score:
        return voice, now
    
   
    return face, now
