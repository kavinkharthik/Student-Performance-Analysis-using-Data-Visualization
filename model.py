import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

def train_and_save_model():
    print("Loading dataset...")
    data = pd.read_csv("student_performance.csv")
    
    # Preprocessing
    data = data.dropna()
    
    # Features and Target
    X = data[["Study_Hours", "Attendance", "Assignment_Marks"]]
    y = data["Marks"]
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    print("Training Linear Regression model...")
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Evaluate score
    score = model.score(X_test, y_test)
    print(f"Model Accuracy (R^2 Score): {score:.4f}")
    
    # Save the model
    print("Saving model to model.pkl...")
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    
    print("Model training and saving complete!")

if __name__ == "__main__":
    train_and_save_model()
