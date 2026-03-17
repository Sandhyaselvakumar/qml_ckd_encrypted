DATA_PATH = "kidney_disease.csv"
MODEL_PATH = "models/qml_ckd_model.pkl"

# Features used for quantum encoding (8 qubits)
FEATURES = [
    "age",
    "bp",
    "bgr",
    "sc",
    "sod",
    "pot",
    "hemo",
    "pcv"
]

TARGET = "classification"