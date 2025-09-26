# 🎧 AI Mood DJ – Emotion-Based Telugu Music Recommender

**Detect emotions through webcam and auto-play Telugu songs based on your mood using Spotify!**  
Built with OpenCV, TensorFlow, and Spotify API.

---

## 📌 Features

- 🎥 Detect facial expressions using your webcam
- 🧠 Predict emotion using a trained CNN model (`emotion_model.h5`)
- 🎵 Play mood-specific **Telugu songs** from Spotify
- 🎯 Real-time face detection and green-box feedback
- ⚙️ Easily customizable for other languages or music platforms

---

## 🧠 How It Works

1. Open your webcam via OpenCV.
2. Detect faces using Haar Cascade.
3. Extract face, resize, and predict emotion using CNN model.
4. Based on the emotion, query Spotify for matching **Telugu** songs.
5. Open the top matching track in your browser.

---

## 🚀 Technologies Used

| Purpose               | Tech Stack                          |
|----------------------|-------------------------------------|
| Emotion detection     | TensorFlow, CNN, Keras              |
| Face capture          | OpenCV, Haar Cascade                |
| Music recommendation  | Spotify Web API + Spotipy           |
| Programming Language  | Python 3.12                         |
| Platform              | VS Code, Windows 11                 |

---


## 📂 Project Structure

ai-mood-dj/
├── emotion_model.h5 # Trained emotion detection model
├── ai_mood_dj.py # Main script
├── requirements.txt # Python dependencies
└── README.md # Project overview (this file)


---

## 🎬 Emojis to Spotify Mapping

| Detected Emotion | Spotify Search Query         |
|------------------|------------------------------|
| Happy            | happy telugu songs           |
| Sad              | sad telugu melody            |
| Angry            | mass telugu bgm              |
| Fear             | thriller telugu bgm          |
| Surprise         | surprise telugu songs        |
| Disgust          | intense telugu rap           |
| Neutral          | calm telugu songs            |

---

## 🛠 Setup Instructions

### 1. Clone the Repo
```bash
git clone https://github.com/yaswinipriyas24/ai-mood-dj.git
cd ai-mood-dj
```
## 2.Install Dependencies
```
pip install -r requirements.txt
```
## 3.Add Your Spotify API Credentials 
### Replace in ai_mood_dj.py:
```
client_id="YOUR_CLIENT_ID"
client_secret="YOUR_CLIENT_SECRET"
```
### Create credentials at: Spotify Developer Dashboard
## 4. Run the App
```
python ai_mood_dj.py
```

