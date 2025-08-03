import cv2
import numpy as np
import webbrowser
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from tensorflow.keras.models import load_model

# --- Load Emotion Detection Model ---
model = load_model("emotion_model.h5")
emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

# --- Spotify Setup ---
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="client_id",
    client_secret="client_secret"
))

# Emotion to Telugu query mapping
emotion_keywords = {
    'Happy': "happy telugu songs",
    'Sad': "sad telugu melody",
    'Angry': "mass telugu bgm",
    'Surprise': "surprise telugu songs",
    'Fear': "thriller telugu bgm",
    'Disgust': "intense telugu rap",
    'Neutral': "calm telugu songs"
}

# --- Detect Emotion from Frame ---
def detect_emotion(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    print(f"🧠 Faces Detected: {len(faces)}")

    for (x, y, w, h) in faces:
        roi = gray[y:y+h, x:x+w]
        roi = cv2.resize(roi, (48, 48))
        roi = roi.astype("float32") / 255.0
        roi = np.expand_dims(roi, axis=0)
        roi = np.expand_dims(roi, axis=-1)
        prediction = model.predict(roi)
        emotion_idx = np.argmax(prediction)
        return emotion_labels[emotion_idx]
    return None

# --- Play a Song from Spotify ---
def play_telugu_song(emotion):
    query = emotion_keywords.get(emotion, "telugu songs")
    results = sp.search(q=query, type='track', limit=5, market='IN')
    tracks = results['tracks']['items']

    if tracks:
        track = tracks[0]
        print(f"🎧 Playing: {track['name']} by {track['artists'][0]['name']}")
        webbrowser.open(track['external_urls']['spotify'])
    else:
        print("⚠️ No track found for this emotion.")

# --- Webcam Loop ---
def main():
    print("📷 Opening webcam... Press 'q' to scan your emotion.")
    cap = cv2.VideoCapture(0)
    detected_emotion = None

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Live face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        cv2.imshow("Emotion Detection - Press 'q' to capture", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            detected_emotion = detect_emotion(frame)
            break

    cap.release()
    cv2.destroyAllWindows()

    if detected_emotion:
        print(f"😊 Detected Emotion: {detected_emotion}")
        play_telugu_song(detected_emotion)
    else:
        print("😐 No emotion detected. Try again!")

if __name__ == "__main__":
    main()
