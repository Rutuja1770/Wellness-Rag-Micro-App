# 🧘‍♀️ Ask Me Anything About Yoga – Wellness RAG Micro-App

A full-stack AI micro-product that answers yoga and wellness-related questions using a **Retrieval-Augmented Generation (RAG)** pipeline with built-in **safety guardrails**.

This project is built as part of **Track B – Wellness RAG Micro-App Challenge**.

---

## 📌 Project Overview

**Ask Me Anything About Yoga** is an AI-powered question-answering system designed to provide **safe, contextual, and transparent yoga guidance**.

### Key Objectives
- Implement a robust **RAG pipeline** (chunking, embeddings, retrieval)
- Ensure **safety-first responses** for risky health-related queries
- Log all interactions in **MongoDB** for analysis
- Display **retrieved sources** clearly in the UI
- Maintain a clean, minimal, user-friendly interface

---

## 🧠 Architecture Overview

Frontend (Streamlit / React)
↓
Backend API (Node.js / FastAPI)
↓
Safety Filter (Keyword-based)
↓
RAG Pipeline

Vector Store (FAISS / Chroma)

Embeddings

Context Retrieval
↓
LLM Answer Generation
↓
MongoDB Logging




---

## 🛠️ Tech Stack

### Frontend
- Streamlit / React (Web UI)
- Simple, clean design
- Loading indicators & source display

### Backend
- Node.js + Express  
  *(Python FastAPI allowed if used consistently)*

### Database
- **MongoDB**
  - User queries
  - Retrieved chunks
  - Final answers
  - Safety flags
  - Feedback
  - Timestamps

### Vector Store
- FAISS / Chroma / Qdrant

### AI Model
- OpenAI / compatible LLM
- Embedding model for vector search

---

## ✨ Core Features

### 🔹 User Interface
- Text input: **“Ask anything about yoga”**
- Ask / Get Answer button
- Loading spinner during response
- AI-generated answer
- **Sources used** section
- Safety warning block (for unsafe queries)
- Feedback buttons: 👍 / 👎

---

## 📚 Knowledge Base

- 30+ yoga-related articles
- Topics covered:
  - Yoga asanas (beginner → advanced)
  - Benefits of poses
  - Contraindications
  - Pranayama techniques
  - Safety precautions
- Content is **self-written or summarized**
- No raw copyrighted scraping
- Sources are cited

---

## 🔍 RAG Pipeline Design

### Chunking
- Chunk size: **300–500 tokens**
- Overlap: **50 tokens**
- Metadata stored:
  - Article title
  - Category
  - Difficulty level

### Embeddings
- Text embedding model
- Stored in vector database

### Retrieval
- Top-K chunks retrieved (`k = 3–5`)
- Only retrieved context used for answer generation

### Prompt Strategy
```text
You are a yoga assistant.
Answer the question using ONLY the context provided.
If the context is insufficient, say so politely.

Context:
{retrieved_chunks}

Question:
{user_query}
