# train.py
import numpy as np
from model import build_model
from model_utils import save_model

def train_and_save():
    X = np.random.rand(100, 10, 4)   # Dummy data
    y = np.random.randint(0, 2, 100)

    model = build_model()
    model.fit(X, y, epochs=5, batch_size=8)
    save_model(model)

if __name__ == "__main__":
    train_and_save()
