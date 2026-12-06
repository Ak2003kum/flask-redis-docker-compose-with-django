# Multi-Container Web App: Flask, Redis & Django

This repository contains a multi-container web application that demonstrates how to connect a web server to a database using Docker and Docker Compose.

## About the Project
This project showcases a classic DevOps architecture. It runs a web application in one container and a Redis database in a separate container. Docker Compose is used to orchestrate them, allowing them to communicate over an internal network. The web app tracks page views and stores the counter securely in the Redis database.

## Technologies Used
- *Python (Flask / Django):* For building the backend web server.
- *Redis:* In-memory database used for storing the view counter.
- *Docker:* To containerize the application and database.
- *Docker Compose:* To orchestrate and run both containers simultaneously.

## How to Run Locally

1. Make sure you have Docker and Docker Compose installed on your machine.
2. Clone this repository:
   ```bash
   git clone https://github.com/Ak2003kum/flask-redis-docker-compose-with-django.git
