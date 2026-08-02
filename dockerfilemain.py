# Use official Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY src/ ./src
COPY heart_model.h5 ./heart_model.h5

# Expose Flask port
EXPOSE 5000

# Run the Flask API
CMD ["python", "src/app.py"]
