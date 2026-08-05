# Financial PII Scrubber

## Project Overview

Financial PII Scrubber is a FastAPI-based application that automatically detects and redacts personally identifiable information (PII) from financial documents before sending the data to an AI model for financial analysis.

The application supports multiple file formats including PDF, DOCX, TXT, and CSV. Scrubbed documents are stored in PostgreSQL, analyzed using the Groq API, and users can ask grounded questions about the document through an integrated chat interface.

---

## Features

- Reads PDF, DOCX, TXT, and CSV files
- Detects and redacts sensitive financial information
- Supports multiple international identifier formats
- Stores scrubbed documents in PostgreSQL
- AI-powered financial analysis using Groq
- Grounded chat based only on stored scrubbed documents
- Simple HTML/CSS/JavaScript frontend

---

## Tech Stack

Backend
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL

Frontend
- HTML
- CSS
- JavaScript

AI
- Groq API (Llama 3)

---

## Project Structure

```
app/
    api/
    database/
    models/
    schemas/
    scrubber/
    services/

frontend/

outputs/

tests/
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd Financial-PII-Scrubber
```

Create virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create a `.env` file.

```
DATABASE_URL=postgresql://postgres:password@localhost/pii_scrubber
GROQ_API_KEY=your_api_key
```

---

## Run PostgreSQL

Create database

```
pii_scrubber
```

---

## Start API

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

## Frontend

Run a local server

```
python -m http.server 9000
```

Open

```
http://localhost:9000
```

---

## API Endpoints

POST

```
/scrub
```

Scrubs all files inside a folder.

POST

```
/analyze/{document_id}
```

Generates AI financial analysis.

POST

```
/chat/{document_id}
```

Grounded question answering.

---

## Limitations

- Image-based scanned PDFs are not supported.
- Chat responses depend on the Groq model.
- PII detection is regex and rule based, so uncommon identifier formats may not be detected.
- Currently supports folder-based processing only.
