import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import numpy as np
import os


# ==========================================
# LOAD DATA
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "city_data.csv"
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "citypulse_model.pkl"
)


data = pd.read_csv(DATA_PATH)


# ==========================================
# FEATURES AND TARGET
# ==========================================

features = [
    "temperature",
    "rainfall",
    "traffic_density",
    "air_quality",
    "accidents"
]

target = "public_complaints"


X = data[features]

y = data[target]


# ==========================================
# TRAIN / TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ==========================================
# RANDOM FOREST MODEL
# ==========================================

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(
    X_train,
    y_train
)


# ==========================================
# PREDICTIONS
# ==========================================

y_pred = model.predict(X_test)


# ==========================================
# MODEL EVALUATION
# ==========================================

mae = mean_absolute_error(
    y_test,
    y_pred
)

rmse = np.sqrt(
    mean_squared_error(
        y_test,
        y_pred
    )
)

r2 = r2_score(
    y_test,
    y_pred
)


# ==========================================
# RESULTS
# ==========================================

print("\n===================================")
print("       CITYPULSE AI MODEL")
print("===================================")

print(
    f"Mean Absolute Error : {mae:.2f}"
)

print(
    f"Root Mean Squared Error : {rmse:.2f}"
)

print(
    f"R² Score : {r2:.2f}"
)


# ==========================================
# FEATURE IMPORTANCE
# ==========================================

print("\nFeature Importance:")

importance = model.feature_importances_

for feature, value in zip(
    features,
    importance
):

    print(
        f"{feature}: {value:.3f}"
    )


# ==========================================
# SAVE MODEL
# ==========================================

joblib.dump(
    model,
    MODEL_PATH
)

print("\n===================================")

print(
    "Model saved successfully!"
)

print(
    MODEL_PATH
)

print(
    "===================================\n"
)