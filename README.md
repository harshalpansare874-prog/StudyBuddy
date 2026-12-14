# 📚 StudyMate AI

**An AI-powered study assistant that lets students interact with their study materials using natural language.**

StudyMate AI is a document-based question-answering application that allows students to upload PDF study materials and ask questions about their contents. Instead of manually searching through lengthy notes, students can ask questions in plain English and receive relevant answers grounded in their uploaded documents.

The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from documents and generate context-aware answers.

## 🎯 Project Objective

The goal of StudyMate AI is to make studying more efficient by combining document processing, semantic search, and Large Language Models (LLMs).

Students should be able to:
- Upload PDF lecture notes, textbooks, or study materials.
- Ask questions about the uploaded document.
- Receive answers based on the document's content.
- Find the original PDF pages supporting the answers.
- Interact with study materials through a simple interface.

## ⚙️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| FastAPI | Backend API |
| React.js | Frontend |
| CSS | User interface styling |
| LLM API | Natural language answer generation |

*Technologies listed above represent the planned project stack. Some components are still under development.*

## 🧠 How It Works

StudyMate AI follows a Retrieval-Augmented Generation (RAG) architecture.

### 1. Document Processing
- The user uploads a PDF.
- PyMuPDF extracts text from the document.
- Extracted text is divided into smaller chunks.
- Original PDF page numbers are preserved as metadata.

### 2. Embedding Generation
- Sentence Transformers converts each text chunk into a numerical vector.
- These embeddings represent the semantic meaning of the text.

### 3. Vector Search
- FAISS stores and searches document embeddings.
- When a student asks a question, the question is converted into an embedding.
- The system retrieves the most relevant document chunks.

### 4. Answer Generation
- Retrieved chunks are passed to an LLM along with the student's question.
- The LLM generates an answer using the retrieved context.
- Relevant PDF page references are provided to help students verify the information.

## 🏗️ Project Architecture

```text
              STUDENT
                 |
                 v
          Upload PDF / Ask Question
                 |
                 v
          FRONTEND (React.js)
                 |
                 v
          BACKEND (FastAPI)
                 |
          +------+------+
          |             |
          v             v
     PDF Processing   User Query
     (PyMuPDF)           |
          |              v
          v         Query Embedding
       Chunking           |
          |               |
          v               |
      Embeddings           |
          |               |
          v               v
             FAISS
          Vector Search
                 |
                 v
         Relevant Chunks
                 |
                 v
             LLM API
                 |
                 v
          Generated Answer
                 |
                 v
        Answer + Page Sources
```

## 📂 Planned Project Structure

```text
StudyMate-AI/
│
├── backend/
│   ├── main.py
│   ├── pdf_processor.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_pipeline.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Current Development Progress

- [x] PDF text extraction using PyMuPDF
- [x] Understanding PDF metadata and page-wise extraction
- [x] Text cleaning and preprocessing
- [x] Text chunking
- [x] Chunk overlap
- [x] Embedding generation using Sentence Transformers
- [x] Understanding cosine similarity
- [x] Basic semantic search
- [ ] Top-K document retrieval
- [ ] FAISS integration
- [ ] RAG pipeline implementation
- [ ] LLM integration
- [ ] FastAPI backend
- [ ] React frontend
- [ ] PDF page citations
- [ ] Testing and deployment

## 🌱 Future Improvements

- Support for multiple PDF uploads.
- Better handling of scanned PDFs using OCR.
- Conversation history.
- Improved document retrieval.
- Source highlighting and page-level references.
- Support for additional document formats.

## 🎓 Learning Outcomes

Through this project, I aim to gain practical experience in:

- Natural Language Processing (NLP).
- Text embeddings and semantic search.
- Vector databases and similarity search.
- Retrieval-Augmented Generation (RAG).
- API development using FastAPI.
- Frontend development using React.
- Integrating AI models into real-world applications.

## 👨‍💻 About the Project

StudyMate AI is a personal learning project focused on exploring how AI, NLP, and full-stack development can be combined to solve a practical problem in education.

**Status:** 🚧 Under Development
