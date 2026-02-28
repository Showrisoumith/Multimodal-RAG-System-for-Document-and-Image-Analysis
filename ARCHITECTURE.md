# Multimodal RAG System Architecture

## Overview

This system implements a modular **Multimodal Retrieval-Augmented Generation (RAG)** pipeline that processes text, images, and OCR-extracted content from documents. It enables cross-modal retrieval and visually grounded answer generation through a REST API.

---

## High-Level Pipeline

Document Ingestion  
↓  
PDF Parsing (Text + Images)  
↓  
OCR on Extracted Images  
↓  
Multimodal Chunk Creation  
↓  
CLIP Embeddings (Text + Image → Shared 512D Space)  
↓  
ChromaDB Persistent Vector Store  
↓  
Retriever (Top-K Multimodal Similarity Search)  
↓  
Generator (VLM-compatible + Mock Fallback)  
↓  
FastAPI `/query` Endpoint  
↓  
JSON Response with Answer + Sources

---

## Component Breakdown

### 1. Ingestion Layer
- **PyMuPDF** extracts text and embedded images from PDFs
- **Pillow/OpenCV** handle image preprocessing
- **Tesseract OCR** extracts text from images
- Output: structured multimodal chunks with metadata:
  - `source`
  - `page_number`
  - `content_type` (text, image, text_from_image)

---

### 2. Chunking Strategy
- Page-level segmentation
- Images stored as independent chunks
- OCR text linked to corresponding image metadata
- Ensures precise grounding and retrieval accuracy

---

### 3. Embedding Layer
- **CLIP ViT-B/32** used for both text and image embeddings
- Produces 512-dimensional vectors
- Shared semantic space enables cross-modal retrieval:
  - text → image
  - image → text (via OCR)

---

### 4. Vector Store
- **ChromaDB PersistentClient**
- Stores:
  - embeddings
  - metadata (source, page, type)
- Prebuilt `chroma_db` included for fast startup
- Enables millisecond similarity search

---

### 5. Retrieval Layer
- Query → CLIP text embedding
- Top-K similarity search across multimodal vectors
- Returns unified context:
  - text chunks
  - OCR text
  - image references

---

### 6. Generation Layer
- VLM-compatible design (GPT-4o supported)
- Offline **mock generator** for evaluation without API keys
- Produces visually grounded answers
- Includes source attribution:
  - document ID
  - page number
  - content type

---

### 7. API Layer
- **FastAPI** implementation
- Endpoint: `POST /query`
- Pipeline:
  1. Retrieve multimodal context
  2. Generate grounded answer
  3. Return JSON response

---

## Deployment Architecture

Docker Container  
→ Preloaded ChromaDB  
→ FastAPI Server (Uvicorn)  
→ REST Endpoint `/query`

Advantages:
- Reproducible environment
- No external API dependency required
- Meets automated evaluation requirements

---

## Design Decisions

| Decision | Rationale |
|----------|-----------|
CLIP embeddings | Unified text-image semantic space |
Page-level chunking | Precise grounding and source attribution |
Persistent ChromaDB | Fast startup and production-style indexing |
Mock generator fallback | Offline evaluation without API keys |
Docker deployment | Automated and reproducible execution |

---

## Performance

- Retrieval latency: milliseconds
- API response time: < 2 seconds (mock mode)
- Meets < 15 second requirement

---

## Future Improvements

- Table structure embeddings
- Hybrid keyword + vector search
- Image-to-text query support
- Real VLM inference with GPU acceleration