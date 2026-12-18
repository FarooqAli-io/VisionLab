from pathlib import Path
from uuid import uuid4
from flask import Flask, request, jsonify, send_from_directory, render_template
from werkzeug.utils import secure_filename
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "weights.pt"
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "outputs"

UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

if not MODEL_PATH.exists():
    raise FileNotFoundError("weights.pt is missing. Put your trained weights.pt file beside app.py.")

print("Loading your trained YOLO model...")
model = YOLO(str(MODEL_PATH))
print("Model loaded.")
print("Classes in this model:", model.names)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 500 * 1024 * 1024

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".mp4", ".mov", ".avi", ".mkv", ".m4v"}

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/predict")
def predict():
    uploaded = request.files.get("file")
    if uploaded is None or uploaded.filename == "":
        return jsonify({"error": "Choose an image or video first."}), 400
    original_name = secure_filename(uploaded.filename)
    extension = Path(original_name).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        return jsonify({"error": "Unsupported file type. Use an image or video."}), 400

    job_id = uuid4().hex[:12]
    input_path = UPLOAD_DIR / f"{job_id}{extension}"
    job_output_dir = OUTPUT_DIR / job_id
    job_output_dir.mkdir(parents=True, exist_ok=True)
    uploaded.save(input_path)

    try:
        confidence = float(request.form.get("conf", "0.50"))
        confidence = max(0.01, min(confidence, 0.99))
        predictions = model.predict(
            source=str(input_path), save=True, project=str(OUTPUT_DIR),
            name=job_id, exist_ok=True, conf=confidence, imgsz=640, verbose=False
        )
        saved_dir = Path(predictions[0].save_dir) if predictions else job_output_dir
        output_files = [f for f in saved_dir.iterdir() if f.is_file() and f.suffix.lower() in ALLOWED_EXTENSIONS]
        if not output_files:
            return jsonify({"error": "The model ran, but no annotated output file was found."}), 500
        output_file = max(output_files, key=lambda f: f.stat().st_mtime)
        detections = []
        if predictions:
            result = predictions[0]
            names = result.names
            if result.boxes is not None:
                for box in result.boxes:
                    class_id = int(box.cls[0].item())
                    score = float(box.conf[0].item())
                    detections.append({
                        "class": names.get(class_id, str(class_id)) if isinstance(names, dict) else names[class_id],
                        "confidence": score
                    })
        return jsonify({"result_url": f"/outputs/{job_id}/{output_file.name}", "detections": detections})
    except Exception as exc:
        return jsonify({"error": f"Detection failed: {str(exc)}"}), 500

@app.get("/outputs/<job_id>/<path:filename>")
def get_output(job_id, filename):
    return send_from_directory(OUTPUT_DIR / job_id, filename)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
