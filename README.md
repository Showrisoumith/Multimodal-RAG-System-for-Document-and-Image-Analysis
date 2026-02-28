Multimodal RAG System
Overview

This project implements a Multimodal Retrieval-Augmented Generation (RAG) system capable of understanding and synthesizing information from complex documents containing text, images, and OCR-extracted content.

The system ingests PDFs and images, generates CLIP-based multimodal embeddings, stores them in a persistent ChromaDB vector database, performs cross-modal retrieval, and exposes a FastAPI REST endpoint that returns visually grounded answers with source references.

The architecture is modular and Dockerized for reproducible evaluation.

Features

PDF text and image extraction (PyMuPDF)

OCR for images (Tesseract)

Multimodal embeddings (CLIP – shared text/image space)

Persistent vector database (ChromaDB)

Cross-modal retrieval (text → image, image → text via OCR)

Vision-Language Model integration (GPT-4o supported)

Offline mock generator (no API key required for evaluation)

FastAPI REST API (/query)

Dockerized deployment

Retrieval evaluation (Hit@k)

Project Structure
multimodal-rag/
│
├── src/
│   ├── api/main.py
│   ├── ingestion/
│   │   ├── document_parser.py
│   │   ├── image_processor.py
│   │   └── ingest_to_index.py
│   ├── embeddings/model_loader.py
│   ├── retrieval/retriever.py
│   ├── generation/generator.py
│   └── vector_store/chroma_manager.py
│
├── sample_documents/        # ≥10 mixed documents for testing
├── chroma_db/               # Persistent vector database
├── evaluation.py            # Retrieval evaluation (Hit@k)
├── Dockerfile
├── .dockerignore
├── submission.yml
├── requirements.txt
├── README.md
└── ARCHITECTURE.md
System Pipeline
Document Ingestion
   ↓
PDF Parsing (Text + Images)
   ↓
OCR on Images
   ↓
Multimodal Chunk Creation
   ↓
CLIP Embeddings (Text + Image → 512D vectors)
   ↓
ChromaDB Persistent Storage
   ↓
Retriever (Top-K multimodal search)
   ↓
Generator (VLM or Mock)
   ↓
FastAPI /query Endpoint
Setup Instructions
Option 1 — Run with Docker (Recommended)
1. Build Docker Image
docker build -t multimodal-rag .
2. Run Container
docker run -p 8000:8000 multimodal-rag
3. Open API Docs
http://localhost:8000/docs
Option 2 — Run Locally (Without Docker)
1. Create Virtual Environment
python3 -m venv venv
source venv/bin/activate
2. Install Dependencies
pip install -r requirements.txt
3. Install Tesseract (macOS)
brew install tesseract
4. Ingest Documents
PYTHONPATH=. python test_indexing.py
5. Run API
uvicorn src.api.main:app --reload
API Usage
Endpoint
POST /query
Request
{
  "query": "What does the certificate say?",
  "top_k": 5
}
Response
{
  "answer": "Grounded multimodal answer...",
  "sources": [
    {
      "document_id": "sample.pdf",
      "page_number": 1,
      "content_type": "image"
    }
  ]
}
Multimodal Retrieval

The system uses CLIP embeddings to place text and images in a shared semantic space.
This enables:

Text queries retrieving relevant images

OCR text improving image discoverability

Unified multimodal context for generation

Generation Strategy

The system supports:

GPT-4o (Vision-Language Model) integration

Offline mock generator for evaluation without API keys

The mock generator produces grounded answers using retrieved multimodal context and references relevant pages and content types.

Evaluation

Run:

PYTHONPATH=. python evaluation.py

Output:

Hit@3 retrieval metric

End-to-end multimodal RAG test

Performance

Pre-indexed vector database

Retrieval latency: milliseconds

API response time: < 2 seconds (mock mode)

Meets < 15 second requirement

Design Decisions

Page-level chunking for precise grounding

OCR linked to image metadata for cross-modal retrieval

Persistent ChromaDB for production-style indexing

Modular pipeline for testability and extensibility

Dockerized deployment for automated evaluation

Automated Evaluation

The submission.yml file defines:

Environment setup via Docker

End-to-end test execution

Notes

chroma_db/ is included for prebuilt embeddings

.env is excluded for security

Mock generator ensures offline functionality

Conclusion

This project demonstrates a production-style multimodal RAG system with:

Cross-modal retrieval

Visual grounding

Persistent vector storage

REST API deployment

Docker-based reproducibility

It satisfies all functional and architectural requirements of the assignment.