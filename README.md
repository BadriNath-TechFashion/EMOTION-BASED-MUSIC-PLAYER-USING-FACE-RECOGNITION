# 🎵 Emotion-Based Music Recommendation System

## 📌 Overview

The Emotion-Based Music Recommendation System is a real-time application that detects human emotions using facial expressions and automatically plays music based on the detected mood. The system combines **computer vision** and **deep learning** to provide a personalized and interactive user experience.

---

## 🚀 Features

* 🎥 Real-time emotion detection using webcam
* 🧠 Deep learning-based facial emotion recognition (CNN)
* 🎵 Automatic music playback based on detected emotion
* 🌐 YouTube music recommendations
* ⚡ Fast and responsive system

---

## 🧠 Technologies Used

* **Python**
* **OpenCV** (Computer Vision)
* **FER Library** (Emotion Detection)
* **TensorFlow / Keras** (Deep Learning Model)
* **Pygame** (Music Playback)
* **Webbrowser Module** (YouTube Integration)

---

## 📊 Dataset

* **FER-2013 Dataset**

  * Contains grayscale facial images (48×48 pixels)
  * Emotion classes: Happy, Sad, Angry, Neutral, Fear, Surprise, Disgust

---

## ⚙️ How It Works

1. Capture video using webcam
2. Detect face using OpenCV
3. Predict emotion using CNN model
4. Map emotion to music category
5. Play music using Pygame or open YouTube link

---

## 📂 Project Structure

```
Emotion-Music-Player/
│── app.py                # Main application
│── emotion.py           # Emotion detection logic
│── music_player.py      # Music handling
│── config.py            # Emotion → music mapping
│── requirements.txt     # Dependencies
│── README.md            # Project documentation
│── assets/              # Music files / images
```

---

## 🛠️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/emotion-music-player.git
cd emotion-music-player
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python app.py
```

---

## ▶️ Usage

* The webcam will open automatically
* The system detects your emotion
* Music plays based on your mood
* Press **'q'** to quit
* Press **'s'** to stop music

---

## 📸 Screenshots

(Add your screenshots here)

---

## 📈 Results

* Accuracy: **~63–65%**
* Real-time emotion detection achieved
* Smooth music transition based on emotion

---

## ⚠️ Limitations

* Moderate accuracy due to dataset limitations
* Sensitive to lighting conditions
* Limited emotion categories
* Requires webcam access

---

## 🔮 Future Improvements

* Improve accuracy using advanced models (ResNet, EfficientNet)
* Add more emotions
* Build mobile/web application
* Integrate Spotify API

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is for educational purposes.

---

## 👨‍💻 Author

**VidyaSagar Adapa**
B.Tech 2nd Year – CSE
SRM University AP

---
