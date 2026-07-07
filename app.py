from flask import Flask, render_template, request
import os

from face_shape import detect_face_shape
from recommendation import get_recommendation

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    if "image" not in request.files:
        return "No file uploaded."

    file = request.files["image"]

    if file.filename == "":
        return "No selected file."

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    face_shape = detect_face_shape(filepath)

    result = get_recommendation(face_shape)

    return render_template(
        "result.html",
        face_shape=face_shape,
        hairstyle=result["hairstyle"],
        beard=result["beard"],
        uploaded_image=file.filename
    )


if __name__ == "__main__":
    app.run(debug=True)