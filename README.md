# 🚨 Disaster Memory Hybrid Search API

A robust FastAPI backend for semantic search of disaster events using Qdrant (Vector Database) and Sentence Transformers. This API allows querying disaster data (floods, fires, earthquakes) with natural language and filtering by severity, location, and time.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Qdrant](https://img.shields.io/badge/Qdrant-Dataset-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- **Python 3.10+**
- **Docker** (to run the Qdrant vector database)

## 🚀 Quick Start

### 1. Start Qdrant
Run Qdrant using Docker. This serves as our vector database.
```bash
docker run -p 6333:6333 -p 6334:6334 \
    -v $(pwd)/qdrant_storage:/qdrant/storage:z \
    qdrant/qdrant
```

### 2. Set Up Environment
Clone the repository (if applicable) and install dependencies.
```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 3. Ingest Data
Load the sample disaster dataset into Qdrant.
```bash
cd scripts
python ingest_data.py
cd ..
```

### 4. Run the API
Start the FastAPI server.
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://127.0.0.1:8000`.

## 📖 API Documentation (Swagger UI)

Interactive API documentation is automatically generated.
1.  Run the server.
2.  Open your browser to: **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

## 🔎 Usage Example

**Endpoint**: `POST /search`

**Request**:
```json
{
  "query": "immediate flood rescue required",
  "limit": 5,
  "severity": "high",
  "hours_ago": 72
}
```

**Curl Command**:
```bash
curl -X POST http://127.0.0.1:8000/search \
  -H "Content-Type: application/json" \
  -d '{"query": "flood rescue", "severity": "high"}'
```

## 📂 Project Structure

```text
.
├── app/
│   ├── api/          # API Route handlers
│   ├── core/         # Config and Settings
│   ├── schemas/      # Pydantic data models
│   ├── services/     # Business logic & Database interactions
│   └── main.py       # App entry point
├── data/             # Dataset files
├── scripts/          # Utility scripts (ingestion)
└── requirements.txt  # Python dependencies
```

## 🛠️ Built With

*   [FastAPI](https://fastapi.tiangolo.com/) - Modern, fast web framework
*   [Qdrant](https://qdrant.tech/) - High-performance vector similarity search engine
*   [Sentence-Transformers](https://www.sbert.net/) - Text embeddings
