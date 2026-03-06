<!-- RUNBOOK.md — maintainer documentation
Purpose
This runbook provides operational guidance for maintaining, updating, and troubleshooting the project. It is intended for engineers responsible for ongoing support or enhancement.

Updating dependencies
Python:

bash
pip install --upgrade -r requirements.txt
JavaScript:

bash
npm update
Adding new API endpoints
Create a new module under src/

Implement the API call with appropriate error handling

Update app.py or api.js to call the new function

Add tests or sample output to the README

Rebuilding and pushing the Docker image
Build:

bash
docker build -t ghcr.io/n-warburton/driot-prep:latest .
Authenticate (if required):

bash
echo <PAT> | docker login ghcr.io -u n-warburton --password-stdin
Push:

bash
docker push ghcr.io/n-warburton/driot-prep:latest
Troubleshooting
Node import errors  
Ensure package.json contains "type": "module" and no duplicate "type" fields.

Python import errors  
Confirm you are running from the repo root so relative imports resolve correctly.

Docker build warnings about Git metadata  
These are safe to ignore; they do not affect functionality.

API failures  
Check network connectivity and validate the external API is reachable.

Architecture overview
Components
Python API client: Fetches JSON data using requests and prints the result.

JavaScript API client: Fetches JSON data using axios and logs the output.

Docker container: Provides a consistent runtime environment for Python execution.

Local runtime: Supports both Python and Node.js execution for development.

Flow
User runs either python src/app.py or node src/api.js.

The script sends an HTTP GET request to a public API endpoint.

The API returns JSON.

The script parses and prints the response.

Docker optionally wraps the Python script for portable execution.

Design considerations
Keeping Python and JavaScript in the same repo demonstrates flexibility across languages.

The src/ folder isolates application logic from configuration and packaging.

The Dockerfile focuses on Python execution, but can be extended to multi‑stage builds if needed.

The structure is intentionally simple to highlight clarity over complexity. -->