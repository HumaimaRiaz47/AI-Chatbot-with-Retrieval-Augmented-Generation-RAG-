# 🤖 AI Chatbot with Retrieval-Augmented Generation (RAG)

An end-to-end AI chatbot built with **Streamlit**, **LangChain**, **Groq**, **Llama 3**, **HuggingFace Embeddings**, and **ChromaDB**. This chatbot answers questions based on uploaded documents, reducing hallucinations by retrieving relevant context before generating responses.

## 🚀 Features

* 💬 Interactive chat interface built with Streamlit
* 🧠 Powered by Llama 3 (8B) through Groq API
* 📄 Retrieval-Augmented Generation (RAG)
* 🔍 Semantic search using HuggingFace Embeddings
* 🗄️ Vector database powered by ChromaDB
* 📚 PDF document processing and indexing
* 💾 Chat history support
* ⚡ Fast inference with Groq

---

## 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* Groq API
* Llama 3 8B
* ChromaDB
* HuggingFace Embeddings
* PyPDF

---

## 📂 Project Structure

```
AI-RAG-Chatbot/
│── app.py                 # Streamlit application
│── requirements.txt       # Project dependencies
│── .env                   # API keys (not committed)
│── data/
│     └── document.pdf
│── chroma_db/             # Vector database
│── utils.py               # Helper functions
│── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-RAG-Chatbot.git
cd AI-RAG-Chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```

---

## 📌 How It Works

1. Load a PDF document.
2. Split the document into text chunks.
3. Convert chunks into embeddings using HuggingFace.
4. Store embeddings in ChromaDB.
5. User submits a question.
6. Relevant document chunks are retrieved.
7. Retrieved context is sent to Llama 3 via Groq.
8. The chatbot generates an accurate response based on the document.

---

## 🔮 Future Improvements

* User authentication
* Dynamic document uploads
* Support for multiple document formats
* Unit testing for RAG pipelines
* Conversation memory
* Web search integration
* Citation and source references
* Docker deployment
* Cloud deployment (AWS, Azure, GCP)

---

## 📷 Demo

Add screenshots or a GIF of your chatbot here.

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repository and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Acknowledgements

* Streamlit
* LangChain
* Groq
* HuggingFace
* ChromaDB
* Meta Llama 3
