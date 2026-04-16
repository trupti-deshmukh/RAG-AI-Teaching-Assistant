import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests
from pathlib import Path

EMBEDDING_PATH = Path(__file__).resolve().parent / 'embeddings.joblib'
_df = None


def load_embeddings():
    global _df
    if _df is None:
        if not EMBEDDING_PATH.exists():
            raise FileNotFoundError(f"Missing embeddings file: {EMBEDDING_PATH}")
        _df = joblib.load(str(EMBEDDING_PATH))
    return _df


def create_embedding(text_list):
    try:
        r = requests.post("http://localhost:11434/api/embed", json={
            "model": "nomic-embed-text",
            "input": text_list,
        })
        r.raise_for_status()
        return r.json().get("embeddings")
    except Exception:
        return None


def inference(prompt):
    try:
        r = requests.post("http://localhost:11434/api/generate", json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False,
        })
        r.raise_for_status()
        return r.json().get("response")
    except Exception:
        return None


def is_rag_available():
    """Return True if the embeddings file exists and the embedding API is reachable."""
    if not EMBEDDING_PATH.exists():
        return False

    test_embeddings = create_embedding(["test"])
    return bool(test_embeddings and isinstance(test_embeddings, list))


def answer_question(question, top_k=5):
    df = load_embeddings()
    embeddings = create_embedding([question])
    if not embeddings:
        return None

    question_vector = np.array(embeddings[0]).reshape(1, -1)
    all_embeddings = np.vstack(df['embedding'].values)
    similarities = cosine_similarity(all_embeddings, question_vector).flatten()
    best_indices = similarities.argsort()[::-1][:top_k]
    best_rows = df.iloc[best_indices]

    prompt = (
        "I am teaching web development in my Sigma web development course. "
        "Here are video subtitle chunks containing video title, video number, start time in seconds, end time in seconds, and the text at that time:\n\n"
        f"{best_rows[['title', 'number', 'start', 'end', 'text']].to_json(orient='records')}\n"
        "---------------------------------\n"
        f'"{question}"\n'
        "Answer in a helpful human way. Mention which video and timestamp covers the answer. If the question is unrelated to the course, say that you can only answer course-related questions."
    )

    response = inference(prompt)
    if response:
        try:
            with open('prompt.txt', 'w', encoding='utf-8') as f:
                f.write(prompt)
            with open('response.txt', 'w', encoding='utf-8') as f:
                f.write(response)
        except Exception:
            pass
    return response


if __name__ == '__main__':
    try:
        query = input("Ask a Question: ").strip()
        answer = answer_question(query)
        if answer:
            print("\n--- AI Assistant Response ---")
            print(answer)
        else:
            print("Failed to generate an answer. Check embeddings or Ollama.")
    except Exception as exc:
        print(f"Error: {exc}")
