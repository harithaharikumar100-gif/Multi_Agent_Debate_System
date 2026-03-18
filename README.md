# 🧠 Multi-Agent Debate System with RAG

An advanced AI project that simulates a **multi-agent debate system** using Large Language Models (LLMs) enhanced with **Retrieval-Augmented Generation (RAG)**.

This system mimics a real debate with:
- 🟢 Pro Agent (supports the topic)
- 🔴 Con Agent (opposes the topic)
- ⚖️ Judge Agent (evaluates and decides winner)

---

## 🚀 Features

- Multi-round AI debate simulation  
- Retrieval-Augmented Generation (RAG)  
- Vector database using FAISS  
- Embeddings using Sentence Transformers  
- Structured and logical argument generation  
- Context-aware and fact-based responses  

---

## 🧠 How It Works

1. User enters a debate topic  
2. System retrieves relevant data using RAG  
3. Pro agent generates supporting arguments  
4. Con agent generates opposing arguments  
5. Debate continues for multiple rounds  
6. Judge agent evaluates and declares the winner  

---

## 🔄 Architecture

```
User Input
   ↓
Convert to Embedding
   ↓
Retrieve Context (FAISS)
   ↓
Pro Agent ↔ Con Agent (Multi-round Debate)
   ↓
Judge Agent (Final Decision)
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/harithaharikumar100-gif/multi-agent-debate-rag.git
cd multi-agent-debate-rag
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 📁 Project Structure

```
multi-agent-debate-rag/
│
├── app.py                # Main application file
├── requirements.txt     # Dependencies
└── README.md            # Project documentation
```

---

## 🔑 Setup API Key

Create a `.env` file in the root directory:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

```bash
python app.py
```

---

## 💬 Example Input

```
AI will replace jobs
```

---

## 📊 Example Output

```
Round 1

🟢 Pro:
Claim: AI increases efficiency...
Explanation: ...
Example: ...

🔴 Con:
Counter Claim: AI leads to unemployment...
Explanation: ...
Example: ...

...

⚖️ Final Judgment

Winner: Pro  
Reason: Stronger arguments with better examples  

Scores:  
Pro: 8/10  
Con: 7/10  
```

---

## 🧩 RAG Implementation

- Documents are stored as a knowledge base  
- Converted into embeddings using Sentence Transformers  
- Stored in FAISS vector database  
- Relevant data is retrieved based on similarity search  
- Retrieved context is injected into prompts  

---

## 🧪 Technologies Used

- Python  
- OpenRouter API (LLM access)  
- Sentence Transformers  
- FAISS (Vector Database)  
- NumPy  
- python-dotenv  

---

## 🚀 Future Improvements

- Streamlit Web UI  
- PDF / Document-based RAG  
- Chat-style interface  
- Multi-agent personalities  
- Deployment (Render / Hugging Face Spaces)  
- Advanced evaluation metrics  

---

## 🏆 Resume Value

This project demonstrates:

- LLM integration  
- Prompt engineering  
- Multi-agent AI systems  
- Retrieval-Augmented Generation (RAG)  
- Vector databases (FAISS)  
- Real-world AI system design  

---

## 🎯 Key Learnings

- Difference between RAG and fine-tuning  
- How embeddings and similarity search work  
- How to design multi-agent workflows  
- How to build context-aware AI systems  

---

## 👩‍💻 Author

Haritha P

---

## ⭐ Support

If you like this project:

- Give it a ⭐ on GitHub  
- Share it with others  
- Use it in your portfolio  

---

## 📌 License

This project is for educational purposes.
