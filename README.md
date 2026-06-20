# Legal AI Document Intelligence Platform

## Overview

Legal AI Document Intelligence Platform is an AI-powered legal document processing, analysis, and retrieval system built using FastAPI, MySQL, Gemini AI, ChromaDB, and Sentence Transformers.

The platform automates legal document understanding by combining OCR, NLP, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and Vector Search.

It enables users to upload legal documents, extract information, generate summaries, analyze contracts, compare multiple documents, auto-generate legal forms, and perform intelligent document retrieval using natural language queries.

---

# Features

## Authentication

* User Registration
* User Login
* JWT Authentication
* Protected APIs
* User Profile Management

---

## Document Management

* Upload PDF Documents
* Store Documents Securely
* Document Metadata Management
* Document History Tracking

---

## OCR & Text Extraction

* Extract Text from PDF Files
* OCR Processing using EasyOCR
* Store Raw Document Text
* Support Scanned Legal Documents

---

## Document Classification

Automatically classify legal documents into categories such as:

* Lease Agreement
* Sale Deed
* Employment Agreement
* Non-Disclosure Agreement (NDA)
* Partnership Agreement
* Service Agreement

---

## Entity Extraction

Extract important legal entities such as:

* Seller Name
* Buyer Name
* Property Address
* Sale Amount
* Effective Date
* Expiry Date
* Contract Parties

---

## Auto E-Stamp Generator

Generate pre-filled legal templates automatically.

### Workflow

Document → Entity Extraction → Template Mapping → PDF Generation

Supported Templates:

* Sale Deed
* Lease Agreement
* Employment Contract
* Custom Legal Forms

---

## Legal Document Summary

Generate AI-powered summaries including:

* Short Summary
* Detailed Summary
* Key Highlights
* Important Dates
* Financial Information

---

## Clause Extraction

Extract important legal clauses:

* Termination Clause
* Payment Clause
* Penalty Clause
* Confidentiality Clause
* Renewal Clause
* Dispute Resolution Clause

---

## Smart Contract Analyzer

Analyze legal contracts and identify:

* Missing Clauses
* Compliance Issues
* Legal Risks
* Contract Completeness
* Recommendations

### Example Output

```json
{
  "score": 84,
  "risk": "Medium",
  "missing_clauses": [
    "dispute_resolution_clause"
  ]
}
```

---

## Multi-Document Comparison

Compare multiple legal documents and identify:

* Added Clauses
* Removed Clauses
* Modified Clauses
* Changed Financial Values
* Legal Risks

---

## AI-Powered Legal Document Retrieval (RAG)

Ask questions across uploaded legal documents.

### Example

Question:

```text
What is the termination clause?
```

Response:

```text
The agreement may be terminated by either party with 30 days written notice.
```

Includes source citations and document references.

---

# System Architecture

```text
PDF Upload
    ↓
OCR Extraction
    ↓
Document Classification
    ↓
Entity Extraction
    ↓
Clause Extraction
    ↓
Contract Analysis
    ↓
Document Comparison
    ↓
RAG Indexing
    ↓
Semantic Search
    ↓
Question Answering
```

---

# Technology Stack

## Backend

* FastAPI
* Python 3.10+
* SQLAlchemy
* Pydantic
* Uvicorn

## Database

* MySQL

## AI / LLM

* Google Gemini
* Sentence Transformers
* Cross Encoder Reranker

## OCR

* EasyOCR

## Vector Database

* ChromaDB

## NLP

* LangChain Text Splitters
* Sentence Transformers

## PDF Generation

* Jinja2
* WeasyPrint

---

# RAG Pipeline

## Step 1: Chunking

RecursiveCharacterTextSplitter

```python
chunk_size=1000
chunk_overlap=200
```

---

## Step 2: Embeddings

Model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

---

## Step 3: Vector Storage

ChromaDB

Metadata Example:

```json
{
  "document_id": "123",
  "chunk_index": 5
}
```

---

## Step 4: Retrieval

Top K Semantic Search

```text
Top 10 Chunks
```

---

## Step 5: Reranking

Model:

```text
cross-encoder/ms-marco-MiniLM-L-6-v2
```

---

## Step 6: Question Answering

Gemini AI generates answers only from retrieved context.

---

# Project Structure

```text
legal_ai_backend/

├── app/
│
├── api/
│   └── v1/
│
├── models/
│
├── schemas/
│
├── repositories/
│
├── services/
│   ├── auth/
│   ├── document/
│   ├── llm/
│   ├── summary/
│   ├── clauses/
│   ├── analyzer/
│   ├── comparison/
│   └── templates/
│
├── rag/
│   ├── chunker.py
│   ├── embeddings.py
│   ├── chroma_service.py
│   ├── retriever.py
│   ├── reranker.py
│   ├── qa_service.py
│   └── indexing_service.py
│
├── uploads/
│
├── templates/
│
├── main.py
│
└── requirements.txt
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd legal_ai_backend
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

Linux / Mac:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env`

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=password
MYSQL_DATABASE=legal_ai

GEMINI_API_KEY=YOUR_API_KEY

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

---

# Run Application

```bash
uvicorn app.main:app --reload
```

Swagger Documentation:

```text
http://localhost:8000/docs
```

---

# API Modules

## Authentication

* POST /auth/register
* POST /auth/login
* GET /auth/me

## Documents

* POST /documents/upload
* GET /documents
* GET /documents/{id}

## Classification

* POST /documents/classify/{id}

## Entity Extraction

* POST /documents/extract/{id}

## Summary

* POST /summary/{document_id}

## Clause Extraction

* POST /clauses/extract/{document_id}

## Contract Analyzer

* POST /analyzer/{document_id}

## Document Comparison

* POST /compare

## Auto E-Stamp Generator

* POST /templates/generate

## AI Chat (RAG)

* POST /chat

---

# Future Enhancements

* Multi-Tenant Support
* Role-Based Access Control (RBAC)
* Hybrid Search (BM25 + Vector Search)
* Legal Citation Detection
* Multilingual Document Support
* Conversation Memory
* Fine-Tuned Legal LLM
* Legal Knowledge Graph
* Real-Time Collaboration

---

# Author

Malkeet Singh

AI Engineer | NLP | Generative AI | RAG Systems | Legal AI
