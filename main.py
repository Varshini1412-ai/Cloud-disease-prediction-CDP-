# main.py
import random
import numpy as np
from flask import Flask, request, jsonify
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Bidirectional, Dense
from twilio.rest import Client

# ---------------- IoT Data Simulation ----------------
def generate_data():
    return {
        "bp": random.randint(90, 160),
        "hr": random.randint(60, 120),
        "glucose": random.randint(70, 200)
    }

# ---------------- Preprocessing ----------------
def preprocess(data):
    bp = data["bp"] / 200
    hr = data["hr"] / 200
    glucose = data["glucose"] / 300
    return np.array([bp, hr, glucose])

# ---------------- Model Training ----------------
X = np.random.rand(100, 10, 3)
y = np.random.randint(0, 2, 100)

model = Sequential()
model.add(Bidirectional(LSTM(32), input_shape=(10, 3)))
model.add(Dense(1, activation='sigmoid'))
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X, y, epochs=3, batch_size=8)
model.save("heart_model.h5")

# ---------------- Flask API ----------------
app = Flask(__name__)
model = Sequential()
model = Sequential()
model = Sequential()
model = Sequential()

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['input']
    arr = np.array([data])
    prediction = model.predict(arr)
    risk = float(prediction[0][0])
    if risk > 0.7:
        send_alert(risk)
    return jsonify({"risk": risk})

# ---------------- Alert System ----------------
def send_alert(risk):
    client = Client("ACCOUNT_SID", "AUTH_TOKEN")
    client.messages.create(
        to="+911234567890",
        from_="+19876543210",
        body=f"ALERT: High risk detected ({risk:.2f})!"
    )

if __name__ == "__main__":
    app.run(port=5000)
