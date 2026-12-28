
# Chirag Self-Healing Software Engineering Platform

## Overview

An AI-powered Self-Healing Software Engineering Platform designed to detect, analyze, and resolve software issues.

The platform aims to improve software reliability through automated failure detection, root cause analysis, and safe issue resolution.

An AI-powered Self-Healing Software Engineering Platform designed to automatically detect, analyze, and resolve software issues. The platform aims to improve system reliability through intelligent monitoring, automated error detection, root cause analysis, and self-healing mechanisms.

## Objectives

- Automated software issue detection.
- Intelligent error analysis.
- Root cause identification.
- Safe and tested issue resolution.
- Improved software reliability.

## Technology Stack

- **Backend:** Python, FastAPI
- **API Documentation:** Swagger UI
- **Database:** PostgreSQL (SQLite alternative for initial stages)
- **Version Control:** Git & GitHub
- **Testing:** Pytest

## Project Structure

```text
self-healing-platform/
├── app/
│   ├── main.py
│   ├── core/
│   ├── modules/
│   ├── database/
│   └── dependencies/
├── core/
├── demo_app/
├── tests/
├── docs/
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd self-healing-platform
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate Virtual Environment

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the application is running:

- Swagger UI: http://127.0.0.1:8000/docs
- API Root: http://127.0.0.1:8000/

## Project Status

Currently in the initial development phase. Features will be implemented progressively according to the project stages.

## Author

Chirag Jain

