# Feynman-based QA System 🧠📄

An intelligent Retrieval-Augmented Generation (RAG) Question-Answering system that allows users to upload documents and ask questions with Feynman-style explanations tailored to different learning levels.

> **Core Philosophy**: Learning clarity over generic answers. Explanations adapted to user expertise level.

---

## ✨ Key Idea: Feynman Technique + RAG

Instead of returning generic answers, this system explains concepts as simply as possible, adapting explanations based on the user's chosen mode:

| Mode | Explanation Style |
|------|------------------|
| `kid` | Very simple, short, no jargon |
| `student` | Step-by-step with simple examples |
| `professional` | Structured, concise, bullet points |
| `expert` | Deeper reasoning, still clear and grounded |

**Safety Feature**: If the answer does not exist in the document, the system explicitly responds:
> "Not enough information in the document."

This enforces understanding over hallucination.

---

## 🚀 Features

- ✅ PDF Upload for document ingestion
- ✅ RAG Pipeline for context-aware answering
- ✅ Feynman-based Explanation Modes (4 levels)
- ✅ ChromaDB Vector Store for fast retrieval
- ✅ LLM Integration via LangChain
- ✅ REST API built with FastAPI

---

## 🗂️ Project Structure

```
Feynman_based_QA_System/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── rag_pipeline.py     # RAG logic (ingestion + retrieval + QA)
│   ├── prompts.py          # Feynman-based prompt templates
│   ├── requirement.txt     # Dependencies
│   ├── data/               # Uploaded PDFs
│   ├── vectorstore/        # ChromaDB persistence
│   └── .env                # Environment variables (not committed)
├── frontend/
│   └── app.py              # Simple UI (Streamlit / experimental)
├── README.md               # This file
└── .gitignore              # Git ignore rules
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Feynman_based_QA_System
```

### 2. Create Virtual Environment

```bash
python -m venv ragvenv
source ragvenv/bin/activate  # On Windows: ragvenv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r backend/requirement.txt
```

### 4. Configure Environment Variables

Create `backend/.env`:

```env
OPENAI_API_KEY=your_api_key_here
LLM_MODEL=gpt-3.5-turbo
TEMPERATURE=0.7
MAX_TOKENS=1000
VECTORSTORE_PATH=./vectorstore
```

---

## ▶️ Usage

### Start Backend Server

```bash
cd backend
uvicorn app:app --reload
```

Backend runs at: `http://localhost:8000`

---

## 🔌 API Endpoints

### 1. Upload PDF Document

**Endpoint**: `POST /upload`

**Request**:
```bash
curl -X POST -F "file=@document.pdf" http://localhost:8000/upload
```

**Response**:
```json
{
  "message": "uploaded",
  "chunks": 42
}
```

### 2. Ask a Question

**Endpoint**: `POST /ask`

**Request Parameters**:
- `question` (string): The question to ask
- `mode` (string): One of `kid` | `student` | `professional` | `expert`

**Request**:
```bash
curl -X POST -d "question=What is this about?" -d "mode=student" http://localhost:8000/ask
```

**Response**:
```json
{
  "answer": "Context-aware explanation tailored to the selected mode..."
}
```

---

## 🧠 How the RAG Pipeline Works

1. **Document Ingestion**: PDF is split into chunks
2. **Embedding**: Chunks are embedded using Sentence Transformers
3. **Storage**: Embeddings stored in ChromaDB for fast retrieval
4. **Retrieval**: Relevant chunks retrieved based on question similarity
5. **Generation**: LLM generates answer using:
   - Retrieved context only
   - Feynman-based explanation prompt
   - Selected explanation mode

---

## 🛠️ Technologies Used

- **FastAPI** - Web framework for building APIs
- **LangChain** - LLM orchestration and RAG framework
- **ChromaDB** - Vector database for embeddings
- **Sentence Transformers** - Text embedding generation
- **PyPDF** - PDF parsing and processing
- **Torch** - Deep learning framework
- **Python-dotenv** - Environment variable management

---

## 🚧 Future Enhancements

- [ ] Support for more document formats (Word, Text, HTML)
- [ ] Multi-language explanations
- [ ] Source citations per answer
- [ ] Session-based chat history
- [ ] Frontend UI improvements
- [ ] Auto mode selection based on question complexity
- [ ] Document metadata search
- [ ] Export explanations as PDFs

---

## 📌 Project Status

**Purpose**: Learning-focused project built to understand:
- RAG internals and pipeline architecture
- Prompt engineering for different explanation styles
- Building explanation-driven QA systems
- Chromatic retrieval and vector embeddings

**Last Updated**: February 2026  
