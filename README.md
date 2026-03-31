# 😊 Smile Detection Screenshot System (Emotion-Based Automation)

A Python-based **AI system that captures a screenshot automatically when you smile**.

This project uses **emotion detection** to recognize when the user is happy and triggers an action (screenshot capture), creating a fun and interactive experience.

---

# 🚀 Features

✔ Real-time emotion detection using webcam
✔ Detects dominant emotion (happy, sad, etc.)
✔ Automatically captures screenshot on smile 😊
✔ Cool on-screen feedback ("Screenshot Saved")
✔ Smart delay to avoid multiple captures

---

# 🛠 Technologies Used

* Python
* OpenCV
* DeepFace (Emotion Detection)
* PyAutoGUI (Screenshot capture)

---

# 📂 Project Structure

```id="y2k7mz"
smile-detection-screenshot
│
├── main.py
└── README.md
```

👉 Rename your file to **main.py** for clean structure.

---

# ⚙️ Installation

1️⃣ Install Python 3.x

2️⃣ Install required libraries:

```bash id="x7p4rl"
pip install opencv-python deepface pyautogui
```

---

# ▶️ How to Run

```bash id="v3n9ks"
git clone https://github.com/ravigautam7739/smile-detection-screenshot.git
cd smile-detection-screenshot
python main.py
```

---

# 🧠 How It Works

1. Webcam captures live video
2. DeepFace analyzes the frame for emotions
3. Detects the **dominant emotion**
4. If emotion = **"happy"**:

   * Screenshot is captured
   * Image is saved automatically
5. A delay ensures multiple screenshots are not taken instantly

---

# 💻 Example Output

```id="c8p2wl"
Emotion: happy

Screenshot Saved ✅
```

Saved file:

```id="m5t9qa"
smile_capture.png
```

---

# 🎯 Use Cases

* Fun AI projects
* Emotion-based automation
* Smart camera apps
* Interactive UI systems
* Social media demo projects

---

# ⚠️ Notes

* Requires webcam
* Works best in good lighting
* DeepFace may take time on first run (model loading)
* Emotion detection may vary slightly

---

# 🔮 Future Improvements

* Save multiple images with timestamps
* Detect other emotions (sad, surprise, etc.)
* Auto-upload to cloud
* Face recognition integration
* GUI interface

---

# ⭐ Support

If you found this project interesting, give it a **star ⭐**.

---

# 📱 Follow for More Projects

I regularly post **Python, AI, and automation projects**.

Stay tuned 🚀
