<!-- # Driot-prep
README.md — end‑user documentation
Overview
This project demonstrates a simple multi‑language API client implemented in both Python and JavaScript. Each script retrieves a JSON payload from a public API and prints the result. The repository includes a Dockerfile for containerised execution and a clean folder structure suitable for extension.

Features
Python API client using requests

JavaScript API client using axios

Containerised execution via Docker

Simple, modular src/ layout

Ready for CI/CD and cloud deployment

Repository structure
Code
driot-prep/
│
├── src/
│   ├── api_client.py
│   ├── app.py
│   └── api.js
│
├── Dockerfile
├── requirements.txt
├── package.json
└── README.md
Prerequisites
Python 3.11+

Node.js 18+ (with npm)

Docker Desktop

Git

Running the Python script
Install dependencies:

bash
pip install -r requirements.txt
Run:

bash
python src/app.py
Running the JavaScript script
Install dependencies:

bash
npm install
Run:

bash
node src/api.js
Running via Docker
Build the image:

bash
docker build -t driot-prep:latest .
Run the container:

bash
docker run --rm driot-prep:latest -->
