provider "aws" {
  region = "us-east-1"
}

resource "aws_ecs_cluster" "disease_cluster" {
  name = "disease-prediction-cluster"
}

resource "aws_ecs_task_definition" "api_task" {
  family                   = "disease-api"
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = "256"
  memory                   = "512"
  container_definitions    = <<DEFINITION
[
  {
    "name": "api",
    "image": "disease-prediction-app:latest",
    "essential": true,
    "portMappings": [
      {
        "containerPort": 5000,
        "hostPort": 5000
      }
    ]
  }
]
DEFINITION
}
