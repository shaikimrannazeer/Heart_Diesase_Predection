import streamlit as st
import requests

st.header("Hope you are doing well! 👋")
st.title("🫀 Heart Disease Prediction App")
st.write("Enter patient details to predict the likelihood of heart disease.")

# --- Input fields ---
age = st.number_input("Age", min_value=1, max_value=120)
sex = st.selectbox("Sex", options=["Male", "Female"])
cp = st.selectbox("Chest Pain Type (0–3)", options=[0, 1, 2, 3])
trestbps = st.number_input("Resting Blood Pressure (mm Hg)", min_value=80, max_value=200)
chol = st.number_input("Cholesterol (mg/dl)", min_value=100, max_value=600)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl?", options=["No", "Yes"])
restecg = st.selectbox("Resting ECG (0–2)", options=[0, 1, 2])
thalach = st.number_input("Maximum Heart Rate Achieved", min_value=60, max_value=220)
exang = st.selectbox("Exercise Induced Angina?", options=["No", "Yes"])
oldpeak = st.number_input("ST Depression (Oldpeak)", min_value=0.0, max_value=10.0, step=0.1)
slope = st.selectbox("Slope (0–2)", options=[0, 1, 2])
ca = st.selectbox("Number of Major Vessels (0–3)", options=[0, 1, 2, 3])
thal = st.selectbox("Thal (1 = Normal, 2 = Fixed Defect, 3 = Reversible Defect)", options=[1, 2, 3])

# --- Prediction button ---
if st.button("Predict Heart Disease"):
    # Prepare the input data (match training columns exactly)
    input_data = {
        "age": age,
        "sex": 1 if sex == "Male" else 0,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": 1 if fbs == "Yes" else 0,
        "restecg": restecg,
        "thalach": thalach,
        "exang": 1 if exang == "Yes" else 0,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }

    try:
        response = requests.post("http://127.0.0.1:5000/predict", json=input_data)
        if response.status_code == 200:
            data = response.json()
            prediction = data.get("prediction")
            message = data.get("message")
            st.success(f"🩺 {message}")
        else:
            st.error(f"❌ Error: {response.status_code}")
    except Exception as e:
        st.error(f"⚠️ Could not connect to the server.\n{e}")

st.markdown("---")
st.markdown("Made with ❤️ using Streamlit and Flask")
st.markdown("Developed by Shaik Imran Nazeer")
st.markdown("GitHub: [Shaik Imran Nazeer](https://github.com/shaikimrannazeer)")
