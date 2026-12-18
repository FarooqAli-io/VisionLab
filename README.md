# VisionLab — Custom YOLO Object Detection

VisionLab is a locally running object-detection web app powered by a custom-trained Ultralytics YOLO model. Upload an image or recorded video, run detection, and view the annotated result in the browser.

## Features

- Custom-trained YOLO object-detection model.
- Image and video detection through a Flask backend.
- Five trained classes: **Caps, Hands, Glasses, Plant pot, and Shoes**.
- Annotated output with bounding boxes and confidence scores.
- Simple dark-themed browser interface.

## Screenshots

### Shoe detection
![VisionLab detecting shoes](screenshots/Screenshot%202026-12-17%20225239.png)

### Hand detection
![VisionLab detecting a hand](screenshots/Screenshot%202026-12-17%20225255.png)

### Cap detection
![VisionLab detecting a cap](screenshots/Screenshot%202026-12-17%20225310.png)

## Project structure

```text
VisionLab/
├── app.py
├── weights.pt                 # Add the trained checkpoint locally
├── requirements.txt
├── START_VISIONLAB.bat
├── screenshots/
│   ├── Screenshot 2026-12-17 225239.png  # Shoes
│   ├── Screenshot 2026-12-17 225255.png  # Hands
│   └── Screenshot 2026-12-17 225310.png  # Cap
└── templates/
    └── index.html
```

## Run on Windows

1. Install Python 3.10–3.13 and ensure the Python Launcher (`py`) is available.
2. Clone or download this repository.
3. Place your trained `weights.pt` file beside `app.py`.
4. Double-click `START_VISIONLAB.bat`.
5. Open **http://127.0.0.1:5000** in your browser.

Keep the terminal open while using the app. Press `Ctrl+C` to stop the server.

### Manual setup

```bash
py -m venv .venv
.venv\\Scripts\\activate
py -m pip install -r requirements.txt
py app.py
```

## Tech stack

- Python
- Flask
- Ultralytics YOLO
- PyTorch
- HTML, CSS, and JavaScript

## Notes

- Detection runs locally; this repository is not a hosted public web app.
- The first installation requires an internet connection.
- The trained checkpoint (`weights.pt`) is not included in the repository yet; add it beside `app.py` before running the app.
- Uploaded media and generated results are stored in local `uploads/` and `outputs/` folders.

## Author

Created as a personal computer-vision project exploring custom object detection and practical AI applications.
