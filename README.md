# Behavioral Health Data System

A minimal data management system for behavioral health services using **FastAPI** and **SQLite**.  
This project demonstrates creating, verifying, and managing consumer data in a behavioral health context.

---

## Features

- Create consumers
- Verify Medicaid eligibility
- Create authorizations for services
- Log service entries
- Validate eligibility and service approvals

---

## Setup

Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the FastAPI application:
```bash
uvicorn app.main:app --reload
```
Access the API at: http://127.0.0.1:8000

API docs available at: http://127.0.0.1:8000/docs

---

## Demo Videos
Step-by-step video demonstrations of the project:

- [Watch the Playlist](https://www.youtube.com/playlist?list=PLgjQN-RUJyF9Xy75jgfA1SR_Nxq-ofn3B)

Each video covers a different part of the project: environment setup, database modeling, CRUD operations, and testing scenarios.

Project Structure
```bash
behavioral-health-data-system/
├── app/
│   ├── main.py         # FastAPI application entry point
│   ├── models.py       # SQLAlchemy ORM models
│   ├── schemas.py      # Pydantic schemas
│   └── database.py     # Database connection and Base
├── venv/               # Python virtual environment
├── README.md
├── requirements.txt
└── health_data.db      # SQLite database (auto-generated)
```
---

## Technologies

Python 3.10+

FastAPI — web framework

SQLAlchemy — ORM for database interactions

SQLite — lightweight database

Uvicorn — ASGI server

Pydantic — data validation

---

## Usage Scenarios

Adding new consumers and verifying eligibility

Creating service authorizations

Logging service entries

Performing validation checks on consumer data

---

## License

This project is open-source and free to use.
