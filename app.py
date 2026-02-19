from flask import Flask, render_template, request, redirect, url_for, session, Response, jsonify
import cv2
import inspect

app = Flask(__name__)
app.secret_key = "secret_key_123"



camera = None
latest_frame = None



from emotion_detection import get_face_emotion_stable
from text_from_voice_to_emotion import get_text_emotion_stable
from fusion_face_text import fuse_emotions
from emotion_music_player import play_music_for_emotion

print("Loaded get_face_emotion_stable from:", inspect.getsourcefile(get_face_emotion_stable))



@app.route("/")
def landing():
    return redirect(url_for("login"))



@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pw = request.form["password"]
        if user and pw:
            session["user"] = user
            return redirect(url_for("dashboard"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["user"])



def generate_frames():
    global camera, latest_frame

    if camera is None:
        camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    while True:
        success, frame = camera.read()
        if not success:
            continue

        latest_frame = frame.copy()  

        ret, buffer = cv2.imencode(".jpg", frame)
        frame = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n"
        )


@app.route("/video_feed")
def video_feed():
    return Response(generate_frames(),
                    mimetype="multipart/x-mixed-replace; boundary=frame")



@app.route("/start_face", methods=["POST"])
def start_face():
    global latest_frame, camera

    print("\n➡️ /start_face CALLED")

    if camera is None:
        camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if latest_frame is None:
        print("⚠️ ERROR: latest_frame is None (no preview yet)")
        return jsonify({"status": "NO_FRAME"})

    print("👍 Frame received → Detecting emotion...")

    face_emotion = get_face_emotion_stable(latest_frame, duration_sec=1.5)

    print("🎯 FACE EMOTION DETECTED:", face_emotion)

    session["face_emotion"] = face_emotion
    return jsonify({"status": "FACE_DONE", "emotion": face_emotion})



@app.route("/start_voice", methods=["POST"])
def start_voice():
    voice_emotion = get_text_emotion_stable()
    session["voice_emotion"] = voice_emotion
    return jsonify({"status": "VOICE_DONE"})


@app.route("/set_neutral_voice", methods=["POST"])
def set_neutral_voice():
    session["voice_emotion"] = "neutral"
    return jsonify({"status": "OK"})



@app.route("/final_result")
def final_result():
    face = session.get("face_emotion", "neutral")
    voice = session.get("voice_emotion", "neutral")

    final_emotion, _ = fuse_emotions(face.lower(), voice.lower(), 0, "neutral")

    play_music_for_emotion(final_emotion)

    return render_template("result.html",
                           face_emotion=face,
                           voice_emotion=voice,
                           final_emotion=final_emotion,
                           username=session.get("user", ""))



if __name__ == "__main__":
    app.run(debug=True, threaded=True)
