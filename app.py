from flask import Flask, request, jsonify, render_template
import pandas as pd
import pickle
import os

app = Flask(__name__)

# --------------------------------
# Load trained Random Forest model, encoders, and RMSE
# --------------------------------
try:
    model = pickle.load(open("model_rf.pkl", "rb"))
    encoders = pickle.load(open("encoders.pkl", "rb"))
    rmse_results = pickle.load(open("rmse.pkl", "rb"))
    print("Model and encoders loaded successfully ✅")
except FileNotFoundError as e:
    print("Model or encoder file missing:", e)
    model, encoders, rmse_results = None, None, None

# --------------------------------
# Load dataset (for city–area mapping)
# --------------------------------
csv_path = "Metro_House_Rent.csv"

if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    df.columns = df.columns.str.strip().str.lower()
    print("Dataset loaded successfully ✅")
else:
    df = pd.DataFrame()
    print("Dataset not found ❌")

# --------------------------------
# Routes
# --------------------------------
@app.route("/")
def index():
    return render_template("index.html")

# --------------------------------
# Model Metrics
# --------------------------------
@app.route("/metrics")
def metrics():
    if rmse_results:
        return jsonify({
            "RandomForest_RMSE": round(rmse_results["RandomForest_RMSE"], 2)
        })
    else:
        return jsonify({"error": "RMSE not available"}), 500

# --------------------------------
# City–Area Mapping
# --------------------------------
@app.route("/locations")
def locations():
    if "city" not in df.columns or "area" not in df.columns:
        return jsonify({"error": "Dataset not loaded properly"}), 500

    city_area_map = df.groupby("city")["area"].unique().to_dict()
    # Convert numpy arrays to lists for JSON
    clean_map = {k: sorted(v.tolist()) for k, v in city_area_map.items()}
    return jsonify(clean_map)

# --------------------------------
# Prediction Endpoint
# --------------------------------
@app.route("/predict", methods=["POST"])
def predict():
    if not model or not encoders:
        return jsonify({"error": "Model not loaded"}), 500

    try:
        data = request.json

        # Ensure all expected keys exist
        required_keys = [
            "city", "area", "rooms", "bathroom", "parking_spaces",
            "floor", "animal_allowance", "furniture"
        ]
        for key in required_keys:
            if key not in data:
                return jsonify({"error": f"Missing field: {key}"}), 400

        # Create input DataFrame (order and names must match training)
        input_data = pd.DataFrame([{
            "city": data["city"],
            "area": data["area"],
            "rooms": data["rooms"],
            "bathroom": data["bathroom"],
            "parking_spaces": data["parking_spaces"],
            "floor": data["floor"],
            "animal_allowance": data["animal_allowance"],
            "furniture": data["furniture"]
        }])

        # Apply label encoding (must match training)
        for col, le in encoders.items():
            if col in input_data.columns:
                input_data[col] = le.transform(input_data[col])

        # Predict rent
        prediction = model.predict(input_data)[0]

        return jsonify({"predicted_rent": round(float(prediction), 2)})

    except Exception as e:
        print("Prediction error:", e)
        return jsonify({"error": str(e)}), 500

# --------------------------------
# Run Flask App
# --------------------------------
if __name__ == "__main__":
    app.run(debug=True)
