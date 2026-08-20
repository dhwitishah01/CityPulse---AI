import joblib
import os

# Project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Model path
MODEL_PATH = os.path.join(BASE_DIR, "model", "citypulse_model.pkl")

# Load trained model
model = joblib.load(MODEL_PATH)

print("================================")
print("      CITYPULSE AI")
print("   Smart City Prediction")
print("================================")

# Get user input
temperature = float(input("Temperature (°C): "))
rainfall = float(input("Rainfall (mm): "))
traffic = float(input("Traffic Density (0-100): "))
air_quality = float(input("Air Quality Index: "))
accidents = float(input("Number of Accidents: "))

# Create input
features = [[
    temperature,
    rainfall,
    traffic,
    air_quality,
    accidents
]]

# Prediction
prediction = model.predict(features)[0]

print("\n--------------------------------")
print("Predicted Public Complaints:", round(prediction, 2))
print("--------------------------------")

# City condition
if prediction >= 50:
    print("⚠️ HIGH CITY RISK")
    print("Recommendation: Immediate city-level attention required.")
elif prediction >= 30:
    print("⚠️ MEDIUM CITY RISK")
    print("Recommendation: Monitor the situation closely.")
else:
    print("✅ LOW CITY RISK")
    print("Recommendation: City conditions are relatively stable.")