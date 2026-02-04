## AI Assignment

## This repository contains solutions for three tasks:

### Data Structures & Algorithms

### API Integration

### Retrieval-Augmented Generation (RAG)

## Files
task_1.py  - Linked List Cycle Detection (DSA)
task_2.py  - Gemini 2.0 Flash API Integration
task_3.py  - RAG using FAISS and PDF documents

### Setup
```bash
1. Create virtual environment (optional)
python -m venv bot
bot\Scripts\activate
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Environment variable
Create a .env file:
```bash
GEMINI_API_KEY=your_api_key_here
```


## Task 1 – Linked List Cycle Detection

Detects the node where a cycle begins in a linked list.

Uses a hash set to track visited nodes.

Run:
```bash
python task_1.py
```

## Task 2 – Gemini API Integration

Sends a prompt to Gemini 2.0 Flash.

Prints the generated response.

API key is loaded from environment variables.

Run:
```bash
python task_2.py
```
Note: API quota errors may occur if the free tier limit is exceeded.

## Task 3 – RAG with FAISS

Loads PDF files from a directory.

Splits text into chunks.

Creates embeddings using HuggingFace.

Stores embeddings in FAISS.

Retrieves relevant content based on a query.

Run:
```bash
python task_3.py
```

### Notes
Do not commit API keys.
.env file is ignored using .gitignore.