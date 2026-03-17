from flask import Flask, render_template, request
import os
from model import predict_ckd

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Manual form input
        age = float(request.form.get("age", 0))
        bp = float(request.form.get("bp", 0))
        bgr = float(request.form.get("bgr", 0))
        sc = float(request.form.get("sc", 0))
        sod = float(request.form.get("sod", 0))
        pot = float(request.form.get("pot", 0))
        hemo = float(request.form.get("hemo", 0))
        pcv = float(request.form.get("pcv", 0))

        features = [age, bp, bgr, sc, sod, pot, hemo, pcv]

        prediction = predict_ckd(features)

        return render_template("result.html", prediction=prediction)

    except Exception as e:

        return render_template("result.html", prediction=str(e))


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["report"]

    if file:

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        # Placeholder for future PDF extraction
        result = "Report uploaded successfully. Feature extraction not implemented yet."

        return render_template("result.html", prediction=result)

    return render_template("result.html", prediction="No file uploaded")


if __name__ == "__main__":
    app.run(debug=True)