# RAG Document Q&A

A small Retrieval-Augmented Generation (RAG) demo that answers questions from your own documents.

Instead of sending the whole document to an LLM, this project first finds the most relevant chunks, then builds an answer only from those chunks. This is the same basic idea used in company chatbots that answer from internal PDFs and help pages.

## How it works
1. **Load** documents from the `data/` folder
2. **Chunk** the text into small overlapping pieces
3. **Embed** each chunk (TF-IDF in this demo, so it runs without an API key)
4. **Retrieve** the top matching chunks for a question using cosine similarity
5. **Answer** using only the retrieved chunks, with sources shown

```text
Question -> Retrieve relevant chunks -> Build prompt with context -> Answer with sources
```

## Tech used
- Python
- scikit-learn (TF-IDF + cosine similarity)
- Designed so the embedding/LLM step can be swapped for OpenAI, Azure OpenAI, or a local model

## Run locally
```bash
pip install -r requirements.txt
python app/main.py "What is RAG?"
python app/main.py "Why chunk documents?"
```

## Example output
```text
Q: What is RAG?
A: Based on the documents: RAG stands for Retrieval-Augmented Generation...
Sources: data/sample.txt (chunk 1)
```

## What I learned
- Why chunk size and overlap matter for answer quality
- How retrieval quality decides the final answer quality
- Why showing sources makes AI answers more trustworthy
- How to structure a RAG pipeline so each step can be replaced

## Author
Abhishek Manoj — Software Engineer, Kerala, India
LinkedIn: https://www.linkedin.com/in/abhishek-manoj-918495448/
