# 🖐️ Hand Gesture Controller

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Google-red)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

> A real-time hand gesture recognition system that lets you control your computer using just your hand movements — no mouse, no keyboard.

---

## 📌 Project Overview

This project uses **computer vision** and **hand landmark detection** to recognize hand gestures through a webcam and map them to computer actions like controlling volume, scrolling, and cursor movement — all in real time.

---

## 🎯 Features

- ✋ Real-time hand detection via webcam
- 🔊 Volume control using finger distance
- 🖱️ Cursor movement with hand position
- 📜 Scroll control with gesture recognition
- ⚡ Low latency — works at 25-30 FPS

---

## 🛠️ Technologies Used

```
Python      — Core language
OpenCV      — Webcam access and image processing
MediaPipe   — Hand landmark detection (21 keypoints)
NumPy       — Distance and coordinate calculations
```

---

## 🖐️ How Hand Detection Works

```
Webcam Frame
     ↓
OpenCV reads frame
     ↓
MediaPipe detects 21 hand landmarks
     ↓
Calculate distances between landmarks
     ↓
Map gesture → Computer action
```

---

## 📁 Project Structure

```
hand-gesture-controller/
│
├── gesture_controller.py    ← Main script
├── hand_tracking.py         ← Hand detection module
├── README.md                ← This file
└── requirements.txt         ← Dependencies
```

---

## ▶️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/Deepaksharma0011/hand-gesture-controller.git
cd hand-gesture-controller
```

### 2. Install required libraries
```bash
pip install opencv-python mediapipe numpy
```

### 3. Run the project
```bash
python gesture_controller.py
```

> ⚠️ Make sure your webcam is connected and working.

---

## 🖐️ Gesture Controls

| Gesture | Action |
|---|---|
| Thumb + Index finger distance | Volume control |
| Open palm movement | Cursor control |
| Two fingers up + scroll motion | Scroll up/down |
| Fist | Stop/Pause |

---

## 👤 Author

**Deepak Sharma**
B.Tech — Artificial Intelligence & Data Science
📧 ds6739820@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/deepak-sharma-1875462ba/)
🌐 [Portfolio](https://insight-weaver-ds.vercel.app/)

---
⭐ If you found this helpful, give it a star!
