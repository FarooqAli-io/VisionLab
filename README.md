# VisionLab — Custom YOLO Object Detection

VisionLab is a locally running object-detection web app powered by a custom-trained Ultralytics YOLO model. Upload an image or recorded video, run detection, and view the annotated result in the browser.

## Features

- Custom-trained YOLO object-detection model.
- Image and video detection through a Flask backend.
- Five trained classes: **Caps, Hands, Glasses, Plant pot, and Shoes**.
- Annotated output with bounding boxes and confidence scores.
- Simple dark-themed browser interface.

## Screenshots

The project screenshots are included in the downloadable project package. Add the three files to `screenshots/` to display them here:
- `screenshots/01-cap-detection.webp`
- `screenshots/02-shoes-detection.webp`
- `screenshots/03-hand-detection.webp`

## Project structure

```text
VisionLab/
├── app.py
├── weights.pt                 # Add the trained checkpoint (not uploaded in this commit)
├── requirements.txt
├── START_VISIONLAB.bat
└── templates/
    └── index.html
```

## Run on Windows

1. Install Python 3.10–3.13 and ensure the Python Launcher (`py`) is available.
2. Download or clone this repository.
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
- The trained checkpoint is approximately 22.5 MB and must currently be added separately as `weights.pt`.
- Uploaded media and generated results are stored in local `uploads/` and `outputs/` folders.

## Author

Created as a personal computer-vision project exploring custom object detection and practical AI applications.
