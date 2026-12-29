# Local AI-Powered CRUD API

A locally hosted REST API built using Python, FastAPI, SQLite, SQLAlchemy, and Ollama (Llama 3.2 1B).

## Features

- Create, read, update, and delete notes.
- Store data locally using SQLite.
- SQLAlchemy ORM database integration.
- Local AI question-answering using Ollama.
- Persistent AI question and answer history.
- Background execution using systemd.
- Automatic service restart on failure.

## Technology Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Ollama
- Llama 3.2 1B
- systemd

## Project Structure

```text
Local-AI-CRUD-API/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
├── requirements.txt
├── README.md
├── .gitignore
└── local-ai-api.service
```

## Installation

### 1. Clone repository

git clone https://github.com/aryanyadav88642-cloud/Local-AI-CRUD-API.git
cd Local-AI-CRUD-API

### 2. Install dependencies

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

### 3. Install Ollama model

ollama pull llama3.2:1b
sudo systemctl start ollama

### 4. Start the API

uvicorn app.main:app --host 127.0.0.1 --port 8000

## API Documentation

Swagger UI: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| POST | /notes | Create note |
| GET | /notes | Retrieve notes |
| PUT | /notes/{note_id} | Update note |
| DELETE | /notes/{note_id} | Delete note |
| POST | /ai/ask | Ask local AI |
| GET | /ai/history | Retrieve AI history |

## Systemd Deployment

sudo systemctl daemon-reload
sudo systemctl enable local-ai-api
sudo systemctl start local-ai-api
sudo systemctl status local-ai-api

## Author

Aryan Yadav

## Project Purpose

This project demonstrates REST API development, database integration, local AI model integration, and Linux service deployment.
