# test_api.py
import pytest
import requests
import json

API_URL = "http://127.0.0.1:5000/predict"
HEADERS = {"Content-Type": "application/json"}

def test_api_running():
    """Check if API endpoint is reachable"""
    payload = {"input": [0.6, 0.4, 0.5, 0.7]}
    response = requests.post(API_URL, headers=HEADERS, data=json.dumps(payload))
    assert response.status_code == 200, f"API not reachable: {response.status_code}"

def test_api_response_format():
    """Check if API returns JSON with 'risk' key"""
    payload = {"input": [0.6, 0.4, 0.5, 0.7]}
    response = requests.post(API_URL, headers=HEADERS, data=json.dumps(payload))
    data = response.json()
    assert "risk" in data, "Response missing 'risk' key"
    assert isinstance(data["risk"], float), "Risk value is not a float"

def test_api_risk_range():
    """Check if risk score is between 0 and 1"""
    payload = {"input": [0.6, 0.4, 0.5, 0.7]}
    response = requests.post(API_URL, headers=HEADERS, data=json.dumps(payload))
    risk = response.json()["risk"]
    assert 0.0 <= risk <= 1.0, f"Risk out of range: {risk}"
