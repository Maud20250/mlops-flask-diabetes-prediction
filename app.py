
from flask import Flask, request, jsonify
import joblib
import numpy as np

# Initialize the Flask application
app = Flask(__name__)

# Load the trained machine learning model
model = joblib.load("diabetes_model.pkl")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Diabetes Prediction API!",
        "status": "Application is running successfully."
    })


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data or "features" not in data:
            return jsonify({
                "error": "Please provide 10 input features."
            }), 400

        features = np.array(data["features"]).reshape(1, -1)

        if features.shape[1] != 10:
            return jsonify({
                "error": "Exactly 10 features are required."
            }), 400

        prediction = model.predict(features)

        return jsonify({
            "prediction": float(prediction[0]),
            "status": "Prediction completed successfully."
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
