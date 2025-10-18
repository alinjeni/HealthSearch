# HealthSearch API
**Software Development Engineer – Checkmed Technical Task**

This project implements a **FastAPI-based backend service** called **HealthSearch** that enables **semantic search over medical notes** using AI text embeddings.  
It demonstrates modern backend development practices including API design, authentication, AI integration, database persistence, and testing.

---

## Features

- **FastAPI RESTful API**
- **Sentence-transformers embeddings** for semantic search
- **Cosine similarity**-based ranking
- **PostgreSQL** for persistent storage
- **Token-based authentication**
- **Input validation** with Pydantic
- **Unit testing** with pytest (using a temporary SQLite database)

---

## API Endpoints

### 1️. `POST /add_note`
Stores a clinical note and generates an embedding.

**Request Body:**
```json
{
  "patient_id": "P001",
  "note": "Patient reports chest pain and shortness of breath."
}
```

**Response:**
```json
{
  "message": "Note added successfully",
  "patient_id": "P001"
}
```

---

### 2️. `GET /search_notes?query=...`
Performs semantic search based on the query text.

**Example:**
```
GET /search_notes?query=headache
```

**Response:**
```json
[
  {
    "patient_id": "P003",
    "note": "Patient complains of headache and nausea.",
    "similarity": 0.7643
  },
  {
    "patient_id": "P001",
    "note": "Patient complains of skin issue.",
    "similarity": 0.7263
  }
]
```

---

## Authentication

All endpoints require an **Authorization header** with a static token:

```
Authorization: Bearer mysecrettoken
```

If the header is missing or invalid, the API returns `401` or `403`.

---

## Setup Instructions

### Prerequisites
- Python 3.10+
- PostgreSQL installed locally
- (Optional) pgAdmin for viewing tables

### 1. Clone or extract the project
```bash
cd healthSearch
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
# or
source venv/bin/activate   # Linux/Mac
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL
Create a database named **healthsearch** in PostgreSQL.
```bash
CREATE DATABASE healthsearch;
```

Then update your credentials in:
```
app/database.py
```

Example:
```python
DATABASE_URL = "postgresql+psycopg2://postgres:admin@localhost:5432/healthsearch"
```

### 🪄 5. Run the application
```bash
uvicorn app.main:app --reload
```

API available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## Design Decisions

| Area | Choice | Reason |
|------|---------|--------|
| **Framework** | FastAPI | Modern async framework, type safety |
| **Embedding Model** | all-MiniLM-L6-v2 | Lightweight, fast, and high-quality |
| **Database** | PostgreSQL | Reliable and production-ready |
| **Embedding Storage** | JSON array | Works without pgvector extension |
| **Search Algorithm** | Cosine Similarity | Simple and accurate for semantic search |
| **Auth** | Static Bearer Token | Lightweight and secure enough for prototype |
| **Testing** | pytest + SQLite | Fast isolated tests without altering main DB |

---

## Running Unit Tests

This project includes automated tests for:
- Note creation
- Semantic search
- Authentication handling

### To run all tests:
```bash
pytest -v
```

Tests automatically use **SQLite (test.db)** — your PostgreSQL data stays safe.

**Sample output:**
```
tests/test_main.py::test_add_note PASSED
tests/test_main.py::test_search_notes PASSED
tests/test_main.py::test_authentication_required PASSED
```

---

## Project Metadata

| Field | Description |
|--------|-------------|
| **Estimated Time Spent** | ~4 hours |
| **Bonus Features Implemented** | Unit Testing |
| **Known Limitations** | Currently computes cosine similarity in Python (not vector DB optimized) |
| **Future Improvements** | Add pgvector or Pinecone for large-scale performance |
| **Assumptions** | Text embeddings model returns meaningful vector similarity for clinical notes |

---

## ❤️ Acknowledgements

Built by **Alin Jeni** as part of the **Software Development Engineer** assessment for **Checkmed**.  
This project demonstrates backend development, AI integration, and secure API design using FastAPI.
