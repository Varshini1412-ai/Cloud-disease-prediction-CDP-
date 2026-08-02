docker build -t disease-prediction-app .
docker run -p 5000:5000 disease-prediction-app
curl -X POST http://127.0.0.1:5000/predict \
-H "Content-Type: application/json" \
-d '{"input":[0.6,0.4,0.5,0.7]}'
