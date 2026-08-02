# model_utils.py
from tensorflow.keras.models import load_model

MODEL_PATH = "heart_model.h5"

def save_model(model):
    model.save(MODEL_PATH)
    print(f"✅ Model saved at {MODEL_PATH}")

def load_trained_model():
    return load_model(MODEL_PATH)

def evaluate_model(model, X_test, y_test):
    loss, acc = model.evaluate(X_test, y_test)
    print(f"Test Accuracy: {acc:.2f}")
    return acc

def predict(model, data):
    return float(model.predict(data)[0][0])
