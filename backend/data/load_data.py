import pandas as pd
import seaborn as sns

# Load the dataset from a CSV file
def load_data():
    """Load the dataset from a CSV file."""
    df = pd.read_csv(r"C:\Users\shaik\Downloads\Heart_Disease_Pred\backend\data\heart.csv")
    return df
