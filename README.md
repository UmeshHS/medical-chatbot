# AI Medical Chatbot

An End-to-End Medical Chatbot using:
- Flask
- LangChain
- OpenAI
- Pinecone
- HuggingFace Embeddings

## Features
- Medical Question Answering
- Vector Search
- PDF Knowledge Base
- Semantic Search
- AI-generated responses

---

# Setup

## 1. Clone Project

```bash
git clone <your_repo_url>
```

## 2. Install Libraries

```bash
pip install -r requirements.txt
```

## 3. Add Environment Variables

Create `.env` file:

```env
PINECONE_API_KEY=your_key
OPENAI_API_KEY=your_key
```

---

# Add Medical PDF

Place your PDF inside:

```bash
data/medical_book.pdf
```

---

# Create Vector Database

Run:

```bash
python src/vector_store.py
```

---

# Start Flask App

```bash
python app.py
```

---

# Open Browser

```bash
http://127.0.0.1:5000
```

---

# Technologies Used

- Python
- Flask
- LangChain
- Pinecone
- OpenAI
- HuggingFace

---

# Future Enhancements

- Voice Assistant
- OCR Prescription Scanner
- Multi-language Support
- Disease Prediction
- Doctor Recommendation