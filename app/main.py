import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app.chunking import chunk_text
from app.retriever import Retriever


def load_chunks(data_dir="data"):
    chunks = []
    for path in sorted(Path(data_dir).glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        for i, chunk in enumerate(chunk_text(text), start=1):
            chunks.append((f"{path} (chunk {i})", chunk))
    return chunks


def answer(question):
    labelled = load_chunks()
    retriever = Retriever([chunk for _, chunk in labelled])
    results = retriever.search(question)
    if not results:
        return "I could not find this in the documents."
    context = " ".join(chunk for chunk, _ in results)
    # In production, send `context` + question to an LLM here.
    sources = ", ".join(label for label, chunk in labelled if chunk in context)
    return f"Based on the documents: {context}\nSources: {sources}"


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "What is RAG?"
    print(f"Q: {question}")
    print(f"A: {answer(question)}")
