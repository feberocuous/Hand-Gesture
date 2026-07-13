# Hand Landmark Detection with MediaPipe and OpenCV

This project provides a basic hand landmark detector using MediaPipe and OpenCV for Python 3.11.

## Setup

1. Activate the virtual environment:
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
   - Windows Command Prompt: `.venv\Scripts\activate.bat`

2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Run

- Use your webcam:

  ```bash
  python main.py
  ```

- Process a single image:
  ```bash
  python main.py --image path/to/image.jpg --output output.jpg
  ```

## Notes

- Press `q` to quit the webcam view.
- The detector draws hand landmarks and connections on the image or video stream.
