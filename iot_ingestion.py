# publisher.py
import random
import time
import paho.mqtt.client as mqtt
import json

# Simulate IoT sensor data
def generate_data():
    return {
        "bp": random.randint(90, 160),       # Blood Pressure
        "hr": random.randint(60, 120),       # Heart Rate
        "glucose": random.randint(70, 200),  # Blood Sugar
        "cholesterol": random.randint(150, 250)
    }

# Publish data to MQTT broker
def publish_data(client):
    data = generate_data()
    payload = json.dumps(data)
    client.publish("health/data", payload)
    print("Published:", payload)

# Setup MQTT connection
def setup_mqtt():
    client = mqtt.Client()
    client.connect("broker.hivemq.com", 1883)  # Free public broker
    return client

if __name__ == "__main__":
    client = setup_mqtt()
    while True:
        publish_data(client)
        time.sleep(2)  # send every 2 seconds
# subscriber.py
import paho.mqtt.client as mqtt
import json
from preprocess import preprocess

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    print("Received:", data)
    processed = preprocess(data)
    print("Processed:", processed)

def setup_mqtt():
    client = mqtt.Client()
    client.on_message = on_message
    client.connect("broker.hivemq.com", 1883)
    client.subscribe("health/data")
    return client

if __name__ == "__main__":
    client = setup_mqtt()
    client.loop_forever()
