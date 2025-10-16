from flask import Flask, request, jsonify
import joblib
import pandas as pd

# Create Flask app
app = Flask(__name__)

# Load the trained model
model = joblib.load(r"C:\Users\shaik\Downloads\Heart_Disease_Pred\backend\model\heart_disease_model.pkl")

@app.route('/predict', methods=['POST'])
def predict():
    """API endpoint to get predictions from the model."""
    data = request.get_json()  # Get JSON data from request

    # Match training columns exactly
    input_df = pd.DataFrame([{
        "age": data["age"],
        "sex": data["sex"],
        "cp": data["cp"],
        "trestbps": data["trestbps"],
        "chol": data["chol"],
        "fbs": data["fbs"],
        "restecg": data["restecg"],
        "thalach": data["thalach"],
        "exang": data["exang"],
        "oldpeak": data["oldpeak"],
        "slope": data["slope"],
        "ca": data["ca"],
        "thal": data["thal"]
    }])

    # Get prediction from model
    prediction = model.predict(input_df)[0]

    # Return result as JSON
    return jsonify({
        'prediction': int(prediction),
        'message': 'Likely to have heart disease' if prediction == 1 else 'Unlikely to have heart disease'
    })

if __name__ == '__main__':
    app.run(debug=True)
