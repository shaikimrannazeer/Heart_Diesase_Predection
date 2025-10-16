"""
The purpose of this file is to load the data from load_data.py,
train the model using train_model.py, and save the trained model to a file.
"""

import joblib
from data.load_data import load_data
from model.train_model import train_model   

def train_and_save():
    """Load data, train the model, and save the trained model to a file."""
    # Load the data
    df = load_data()
    print("Data loaded successfully.")

    # Train the model
    model = train_model(df)
    print("Model trained successfully.")

    # Save trained model (only once)
    joblib.dump(model, r"C:\Users\shaik\Downloads\Heart_Disease_Pred\backend\model\heart_disease_model.pkl")
    print("Trained model saved as 'heart_disease_model.pkl'.")

if __name__ == "__main__":
    train_and_save()
