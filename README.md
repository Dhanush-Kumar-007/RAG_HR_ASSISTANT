# 🤖 RAG-Based HR Policy Chatbot

An AI-powered HR Policy Chatbot that leverages **Retrieval-Augmented Generation (RAG)** to provide accurate and context-aware answers from company HR policy documents.

Instead of relying only on the Large Language Model's knowledge, this chatbot searches the organization's HR documents, retrieves the most relevant information, and generates reliable responses.

---

## 🚀 Features

- 📄 Upload and process HR Policy PDF documents
- 🔍 Semantic search using vector embeddings
- 🤖 AI-generated answers using Large Language Models (LLMs)
- ⚡ Retrieval-Augmented Generation (RAG)
- 💬 Interactive chatbot interface
- 🎯 Context-aware responses
- 📚 Fast document indexing and retrieval

---

## 🛠 Tech Stack

### Backend
- Python
- Flask

### AI/ML
- LangChain
- Sentence Transformers
- Large Language Models (LLM)
- Retrieval-Augmented Generation (RAG)

### Vector Database
- FAISS

### Frontend
- HTML
- CSS
- JavaScript

### Document Processing
- PyPDF

---

## 📂 Project Structure

```
RAG-Based-Chatbot-HR-Policy/
│
├── resources/                # HR Policy PDF files
├── static/
│   └── css/
│
├── templates/
│
├── app.py                    # Flask application
├── QueryProcessor.py         # Query processing pipeline
├── pdfreader.py             # Reads PDF documents
├── dataprocessor.py         # Cleans and preprocesses text
├── chunker.py               # Splits documents into chunks
├── embedder.py              # Generates embeddings
├── vectorstore.py           # Stores embeddings in FAISS
├── llm.py                   # LLM integration
├── recreate_index.py        # Rebuilds vector database
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

1. HR policy PDF documents are uploaded.
2. PDFs are parsed and cleaned.
3. Documents are split into smaller chunks.
4. Each chunk is converted into vector embeddings.
5. Embeddings are stored in a FAISS vector database.
6. User submits a question.
7. Relevant document chunks are retrieved.
8. Retrieved context is sent to the LLM.
9. The chatbot generates an accurate response grounded in company policy.

---

## 🧠 RAG Pipeline

```
PDF Documents
      │
      ▼
 PDF Reader
      │
      ▼
Data Preprocessing
      │
      ▼
Text Chunking
      │
      ▼
Embedding Generation
      │
      ▼
FAISS Vector Store
      │
      ▼
User Question
      │
      ▼
Similarity Search
      │
      ▼
Relevant Chunks
      │
      ▼
Large Language Model
      │
      ▼
Final Answer
```

---

## 💻 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/RAG-Based-Chatbot-HR-Policy.git
```

Navigate into the project

```bash
cd RAG-Based-Chatbot-HR-Policy
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

## 📌 Example Questions

- What is the company's leave policy?
- How many casual leaves are allowed?
- What is the work-from-home policy?
- What are the office working hours?
- Explain maternity leave policy.
- What are employee benefits?
- What is the probation period?
- How can I apply for leave?

---

## 📈 Future Improvements

- Multi-PDF support
- Multi-user authentication
- Voice-enabled chatbot
- OCR support for scanned PDFs
- Chat history
- Source citation for answers
- Admin dashboard
- Cloud deployment
- Hybrid Search (BM25 + Vector Search)
- Fine-tuned enterprise LLM

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Dhanush Kumar N.**

Computer Science & Engineering (AI & ML)

Passionate about Artificial Intelligence, Machine Learning, and Full-Stack Development.

GitHub: https://github.com/Dhanush-Kumar-007
