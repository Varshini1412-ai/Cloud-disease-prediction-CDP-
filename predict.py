# predict.py
import numpy as np
from model_utils import load_trained_model, predict

if __name__ == "__main__":
    model = load_trained_model()
    sample = np.random.rand(1, 10, 4)  # Example input
    risk = predict(model, sample)
    print("Predicted Risk:", risk)
