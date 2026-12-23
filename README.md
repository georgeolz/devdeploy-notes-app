# DevDeploy Notes API

A containerized Flask notes API built with production-style Docker practices.

## Endpoints

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/` | `GET` | Service metadata and available routes |
| `/notes` | `GET` | Returns the list of notes in JSON format |
| `/health` | `GET` | Health check endpoint returning status and UTC timestamp |

## Production Practices Used

- **Lightweight Base Image:** Built on `python:3.12-slim` to keep the image small and reduce attack surface.
- **Layer Caching:** Copies and installs `requirements.txt` before `app.py` so code changes do not force full dependency reinstalls.
- **Non-Root Container:** Runs under a dedicated `appuser` account instead of `root`.
- **Production WSGI Server:** Uses **Gunicorn** instead of Flask's built-in development server.
- **Health Checks:** Includes a built-in Docker `HEALTHCHECK` pinging `/health` every 30 seconds.
- **Clean Build Context:** Uses `.dockerignore` to exclude `.git`, caches, and local files.

## Run with Docker

Build the image:
```bash
docker build -t devdeploy .