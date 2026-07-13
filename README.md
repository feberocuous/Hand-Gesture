# ✋ Hand Landmark Detection with MediaPipe and OpenCV

A lightweight Python application that performs **real-time hand landmark detection** using **MediaPipe** and **OpenCV**. The application detects hands from a webcam or a static image and draws the **21 MediaPipe hand landmarks** along with their connections.

---

# 🚀 Setup & Installation

## 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/<repository-name>.git
cd <repository-name>
```

## 2. Create a Virtual Environment (Recommended)

```bash
python -m venv .venv
```

## 3. Activate the Virtual Environment

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

### macOS/Linux

```bash
source .venv/bin/activate
```

## 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

# ▶️ Running the Project

## Webcam Detection

```bash
python main.py
```

## Detect Hand Landmarks on an Image

```bash
python main.py --image path/to/image.jpg
```

## Save the Annotated Image

```bash
python main.py --image path/to/image.jpg --output output.jpg
```

---

# 📖 About

This project implements a **real-time hand landmark detection system** using **MediaPipe Hands** and **OpenCV**.

The detector identifies one hand from either a live webcam feed or a static image and overlays the complete set of **21 hand landmarks** with their corresponding skeletal connections. The modular implementation separates the detection logic from the application interface, making the code easy to understand and extend.

This project serves as a foundation for applications such as:

- Hand Gesture Recognition
- Virtual Mouse Control
- Sign Language Recognition
- Human–Computer Interaction
- Computer Vision Learning Projects

---

# ✨ Features

- ✅ Real-time hand landmark detection
- ✅ Detects up to one hand (configurable)
- ✅ Supports webcam input
- ✅ Supports static image processing
- ✅ Option to save annotated images
- ✅ Clean and modular Python implementation
- ✅ Built using MediaPipe Hands API

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.11+ | Programming Language |
| MediaPipe | Hand Landmark Detection |
| OpenCV | Image Processing & Webcam Capture |
| NumPy | Numerical Operations |

---

# 📂 Project Structure

```text
.
├── hand_detector.py        # Hand detection and landmark drawing
├── main.py                 # Main application
├── requirements.txt        # Project dependencies
└── README.md
```

---

# ⚙️ Command-Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--image` | Path to an image for detection | Webcam |
| `--device` | Camera device index | `0` |
| `--output` | Save annotated image | Not saved |

### Examples

Run with webcam:

```bash
python main.py
```

Use a different camera:

```bash
python main.py --device 1
```

Detect landmarks in an image:

```bash
python main.py --image images/hand.jpg
```

Save the output:

```bash
python main.py --image images/hand.jpg --output result.jpg
```

---

# 📦 Requirements

The project depends on:

```text
opencv-python
mediapipe
numpy
```

Or install them manually:

```bash
pip install opencv-python mediapipe numpy
```

---

# 📝 Notes

- Press **Q** to exit the webcam window.
- The application automatically detects and draws hand landmarks.
- Ensure your webcam is connected before running the project.
- If your webcam does not open, try another device index:

```bash
python main.py --device 1
```
