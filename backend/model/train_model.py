import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
import joblib

def train_model(df):
    """Train a RandomForestClassifier model on the given dataframe."""

    # Separate features and target
    X = df.drop('target', axis=1)
    y = df['target']

    # Identify column types
    categorical_cols = X.select_dtypes(include=['object', 'category']).columns
    numerical_cols = X.select_dtypes(include=['int64', 'float64']).columns

    print("Categorical columns:", list(categorical_cols))
    print("Numerical columns:", list(numerical_cols))

    # Preprocessing for numeric columns
    numerical_transformer = SimpleImputer(strategy='mean')

    # Preprocessing for categorical columns (impute + encode)
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('encoder', OneHotEncoder(handle_unknown='ignore'))
    ])

    # Combine preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ]
    )

    # Full pipeline: preprocessing + model
    model = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(random_state=42))
    ])

    # Split and train
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model.fit(X_train, y_train)

    # Save trained model
    joblib.dump(model, r'C:\Users\shaik\Downloads\Heart_Disease_Pred\backend\model\heart_disease_model.pkl')
    print("Model trained and saved as 'heart_disease_model.pkl'")

    return model
