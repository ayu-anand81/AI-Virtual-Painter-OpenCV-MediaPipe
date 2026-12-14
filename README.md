# 🎨 AI Virtual Painter

An AI-powered virtual drawing application that lets users create digital artwork using only **hand gestures** captured through a webcam. Built with **Python, OpenCV, and MediaPipe**, this project demonstrates real-time hand tracking, gesture recognition, and computer vision techniques to create a touch-free drawing experience.


##  Overview

The AI Virtual Painter uses MediaPipe's hand landmark detection to track the user's hand in real time. Different finger gestures are interpreted as drawing or selection commands, allowing users to switch colors, erase drawings, and paint on a virtual canvas without any physical input device.

This project was built to explore practical applications of **/Computer Vision /** and **Human-Computer Interaction (HCI)** while gaining hands-on experience with real-time image processing.

---

## ✨ Features

* 🎨 Draw using hand gestures
* 🖐️ Real-time hand landmark detection
* 🌈 Multiple brush colors
* 🧽 Eraser mode
* 🖌️ Adjustable brush thickness
* ⚡ Smooth real-time performance using OpenCV

---

## 🛠️ Tech Stack

* Python
* OpenCV
* MediaPipe
* NumPy

---

## 📂 Project Structure

```text
AI-Virtual-Painter/
│
├── Header/                  # Toolbar images
├── ai_virtual_painter.py    # Main application
├── hand_tracking_module.py  # Hand detection module
├── requirements.txt
├── README.md
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/your-username/AI-Virtual-Painter-OpenCV-MediaPipe.git
cd AI-Virtual-Painter-OpenCV-MediaPipe
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python ai_virtual_painter.py
```

---

## 🎮 How It Works

* Raise **two fingers** to enter selection mode.
* Hover over the toolbar to choose a color or the eraser.
* Raise **only the index finger** to enter drawing mode.
* Move your finger to draw on the virtual canvas.
* The application continuously tracks hand landmarks and updates the drawing in real time.

---

## 📸 Demo

The repository includes a demonstration video showing the virtual painter in action.

During testing with two children, I observed that the younger child's hand was occasionally more difficult to detect. Since MediaPipe relies on visible hand landmarks, smaller hands occupying fewer pixels in the camera frame can make detection less consistent. This project reflects real-world testing and highlights both the capabilities and practical limitations of current hand-tracking models.
https://www.linkedin.com/posts/ayushi-sahu-292130320_artificialintelligence-computervision-opencv-ugcPost-7483754090355867648-13I3/?utm_source=share&utm_medium=member_desktop&rcm=ACoAAFEtQI4BmH52zyD6plsedCXy-ok-SkgwXpM

---

## 📚 What I Learned

Through this project, I gained practical experience with:

* Real-time Computer Vision
* Hand Landmark Detection
* Gesture Recognition
* Image Processing using OpenCV
* Human-Computer Interaction
* Debugging real-time AI applications

---

## 🔮 Future Improvements

* Support for custom gestures
* Shape drawing (rectangle, circle, line)
* Save drawings as images
* Undo/Redo functionality
* Dynamic brush thickness using gestures
* Improved robustness under varying lighting conditions and hand sizes

---

## 🤝 Contributing

Contributions, suggestions, and feedback are always welcome. Feel free to fork the repository and open a pull request.

---

## ⭐ Support

If you found this project interesting or helpful, consider giving the repository a ⭐. It motivates me to continue building and sharing more AI and Computer Vision projects.

Thank you for visiting! AND looking my work.
