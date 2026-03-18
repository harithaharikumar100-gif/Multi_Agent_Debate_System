import os
import requests
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

# -------------------- LOAD API KEY --------------------
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

# -------------------- RAG SETUP --------------------

# Knowledge base (you can expand this later)
documents = [
    "Artificial Intelligence improves healthcare through early diagnosis.",
    "AI can lead to job loss due to automation.",
    "Remote work increases flexibility but reduces team collaboration.",
    "Social media negatively affects mental health.",
    "AI creates new job opportunities in tech industries.",
    "Automation increases productivity but may reduce human involvement."
]

# Load embedding model
embed_model = SentenceTransformer('all-MiniLM-L6-v2')

# Convert documents to vectors
doc_embeddings = embed_model.encode(documents)

# Create FAISS index
index = faiss.IndexFlatL2(doc_embeddings.shape[1])
index.add(np.array(doc_embeddings))


# -------------------- RETRIEVAL FUNCTION --------------------

def retrieve_data(query, k=2):
    query_embedding = embed_model.encode([query])
    distances, indices = index.search(np.array(query_embedding), k)

    results = [documents[i] for i in indices[0]]
    return "\n".join(results)


# -------------------- LLM FUNCTION --------------------

def generate_response(prompt):
    try:
        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "openai/gpt-3.5-turbo",  # Free model
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(url, headers=headers, json=data)
        result = response.json()

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return f"Error: {str(e)}"


# -------------------- AGENTS --------------------

def pro_agent(topic, history):
    context = retrieve_data(topic)

    prompt = f"""
You are an expert debater who STRONGLY SUPPORTS the topic.

Use the context below to strengthen your argument.

Context:
{context}

Topic: {topic}

Debate so far:
{history}

Give:
1. Claim
2. Explanation
3. Example
"""
    return generate_response(prompt)


def con_agent(topic, history):
    context = retrieve_data(topic)

    prompt = f"""
You are a critical thinker who STRONGLY OPPOSES the topic.

Use the context below.

Context:
{context}

Topic: {topic}

Debate so far:
{history}

Give:
1. Counter Claim
2. Explanation
3. Example
"""
    return generate_response(prompt)


def judge_agent(topic, history):
    context = retrieve_data(topic)

    prompt = f"""
You are a fair judge.

Context:
{context}

Topic: {topic}

Full debate:
{history}

Evaluate based on:
- Logic
- Clarity
- Examples

Output format:

Winner:
Reason:
Scores:
Pro: X/10
Con: X/10
"""
    return generate_response(prompt)


# -------------------- MULTI-ROUND DEBATE --------------------

def run_debate(topic, rounds=3):
    history = ""

    for i in range(rounds):
        print(f"\nRound {i+1}")

        pro = pro_agent(topic, history)
        print(f"\n🟢 Pro:\n{pro}")

        history += f"\nPro: {pro}"

        con = con_agent(topic, history)
        print(f"\n🔴 Con:\n{con}")

        history += f"\nCon: {con}"

        # Limit history (important)
        history = history[-2000:]

    print("\n⚖️ Final Judgment:\n")
    result = judge_agent(topic, history)
    print(result)


# -------------------- RUN --------------------

if __name__ == "__main__":
    topic = input("Enter debate topic: ")
    run_debate(topic)