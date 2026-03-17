import pickle
import numpy as np
import os

# Path to trained model
MODEL_PATH = os.path.join("models", "qml_ckd_model.pkl")

# Load trained model
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)


def predict_ckd(features):
    """
    Predict CKD using trained quantum ML model
    features: list of 8 values
    """

    features = np.array(features).reshape(1, -1)

    prediction = model.predict(features)[0]

    if prediction == 1:
        return "CKD Detected"
    else:
        return "No CKD Detected"