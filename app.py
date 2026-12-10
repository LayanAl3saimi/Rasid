
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from analyzer import analyze_firmware
import os
import uuid

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

ALLOWED_EXTENSIONS = {".bin", ".img", ".fw", ".zip"}

CAMERA_TYPES = {
    "dashcam": "كاميرا سيارة (Dash Cam)",
    "ipcamera": "كاميرا مراقبة (IP Camera)"
}


def allowed_file(filename):
    extension = os.path.splitext(filename)[1].lower()
    return extension in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():

    camera_type = request.form.get("camera_type")

    if camera_type not in CAMERA_TYPES:
        return "الرجاء اختيار نوع كاميرا صحيح."

    if "firmware" not in request.files:
        return "لم يتم اختيار ملف."

    file = request.files["firmware"]

    if file.filename == "":
        return "الرجاء اختيار ملف."

    if not allowed_file(file.filename):
        return "نوع الملف غير مدعوم."

    original_filename = secure_filename(file.filename)

    if not original_filename:
        return "اسم الملف غير صالح."

    extension = os.path.splitext(original_filename)[1].lower()

    unique_filename = uuid.uuid4().hex + extension

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_filename
    )

    file.save(file_path)

    # تحليل ملف Firmware
    analysis = analyze_firmware(file_path)

    # عرض نتائج التحليل
    return render_template(
        "result.html",
        camera_type=CAMERA_TYPES[camera_type],
        filename=original_filename,
        analysis=analysis
    )


@app.errorhandler(413)
def file_too_large(error):
    return "حجم الملف أكبر من الحد المسموح (100 MB).", 413


if __name__ == "__main__":
    app.run(debug=False)
