import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from config import DATA_PATH, FEATURES, TARGET


def load_data():

    # Load dataset
    df = pd.read_csv(DATA_PATH)

    # Remove whitespace from string columns
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].astype(str).str.strip()

    # Fix target values
    df[TARGET] = df[TARGET].str.replace("\t", "")
    df[TARGET] = df[TARGET].replace({
        "ckd": 1,
        "notckd": 0
    })

    # Convert to integer
    df[TARGET] = pd.to_numeric(df[TARGET], errors="coerce")

    # Fill missing target values
    df[TARGET] = df[TARGET].fillna(0)

    # Fill missing data
    df = df.ffill()

    # Select features and target
    X = df[FEATURES]
    y = df[TARGET]

    # Convert features to numeric
    X = X.apply(pd.to_numeric, errors="coerce")

    # Fill missing feature values
    X = X.fillna(X.mean())

    # Normalize features
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y.values.astype(int), scaler