# 📚 StudyBuddy AI

An AI-powered study companion that helps students understand their study materials through natural language questions.

Upload a PDF, ask questions about its contents, and receive AI-generated answers grounded in the uploaded document, with page references.

## Features

- **PDF Upload:** Upload study materials in PDF format.
- **Text Extraction:** Extract text from PDF documents using PyMuPDF.
- **Text Chunking:** Split extracted text into smaller overlapping chunks.
- **Semantic Search:** Generate embeddings using Sentence Transformers and retrieve relevant content using FAISS.
- **AI-Powered Answers:** Generate contextual answers using Google's Gemini API.
- **Page References:** Include original PDF page numbers in answers.
- **Interactive Chat:** Ask multiple questions through a Streamlit interface.
- **Document Validation:** Handle PDFs with no extractable text.
- **Duplicate Detection:** Use SHA-256 hashing to identify previously uploaded files.

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Language | Python |
| PDF Processing | PyMuPDF |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| LLM | Google Gemini |
| Database | SQLite |
| API Communication | REST API |

## Project Architecture

```text
                STUDENT
                   |
                   v
             STREAMLIT UI
                   |
                   v
                FASTAPI
                   |
          +--------+--------+
          |                 |
          v                 v
      PDF UPLOAD        USER QUERY
          |                 |
          v                 v
     TEXT EXTRACTION   QUERY EMBEDDING
          |                 |
          v                 v
      CHUNKING          FAISS SEARCH
          |                 |
          v                 v
      EMBEDDINGS <---- RETRIEVED CHUNKS
          |                 |
          v                 v
         FAISS          GEMINI API
                            |
                            v
                     GENERATED ANSWER
                            |
                            v
                       STREAMLIT UI
```

## Project Structure

```text
StudyBuddy/
│
├── backend/
│   ├── database.py
│   ├── embeddings.py
│   ├── ingestion.py
│   ├── main.py
│   ├── rag.py
│   └── vector_store.py
│
├── frontend/
│   ├── assets/
│   │   └── studybuddy_logo.webp
│   └── app.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd StudyBuddy
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from Google AI Studio.

### 5. Start the backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

## Current Limitations

- OCR support for scanned PDFs is not implemented.
- FAISS indexes are currently stored in application memory.
- Chat history is maintained within the Streamlit session.