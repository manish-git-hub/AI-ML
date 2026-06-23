# 📚 PDF RAG Assistant

A Retrieval-Augmented Generation (RAG) application that allows you to ask questions about PDF documents using AI. Built with FastAPI, Streamlit, Mistral AI, and ChromaDB.

## 🌟 Features

- **PDF Question Answering**: Ask natural language questions about your PDF documents
- **Intelligent Retrieval**: Uses vector embeddings to find relevant context
- **Typo Tolerance**: Handles spelling variations in queries (e.g., "alizabeth" → "Elizabeth")
- **Chat Interface**: User-friendly Streamlit chat interface
- **Fast API Backend**: RESTful API built with FastAPI
- **Persistent Storage**: ChromaDB for efficient vector storage

## 🏗️ Architecture

```
PDF-RAG/
├── backend/
│   ├── main.py          # FastAPI server
│   ├── rag.py           # RAG logic with improved retrieval
│   ├── ingest.py        # PDF processing and embedding
│   └── chroma_db/       # Vector database storage
├── frontend/
│   └── app.py           # Streamlit UI
├── documents/
│   └── *.pdf            # Your PDF documents
├── .env                 # Environment variables
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Mistral AI API Key ([Get one here](https://console.mistral.ai/))

### Installation

1. **Clone the repository**
   ```bash
   cd PDF-RAG
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   MISTRAL_API_KEY=your_mistral_api_key_here
   ```

4. **Add your PDF document**
   
   Place your PDF file in the `documents/` folder.

### Usage

#### Step 1: Ingest PDF Document

Process your PDF and create embeddings:

```bash
cd backend
python ingest.py
```

This will:
- Load the PDF from `documents/` folder
- Split it into chunks
- Create embeddings using Mistral AI
- Store vectors in ChromaDB

#### Step 2: Start the Backend API

```bash
cd backend
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

#### Step 3: Launch the Frontend

In a new terminal:

```bash
cd frontend
streamlit run app.py
```

The UI will open in your browser at `http://localhost:8501`

## 📖 How It Works

1. **Document Ingestion**
   - PDF is loaded using PyPDFLoader
   - Text is split into chunks (1000 chars with 200 overlap)
   - Each chunk is embedded using Mistral's embedding model
   - Embeddings are stored in ChromaDB

2. **Question Answering**
   - User asks a question via Streamlit UI
   - Question is embedded and used to search ChromaDB
   - Top 10 most similar chunks are retrieved
   - Chunks with similarity score < 1.5 are filtered
   - Context is sent to Mistral AI LLM with the question
   - LLM generates answer based only on provided context

## 🔧 Configuration

### Adjust Retrieval Parameters

Edit `backend/rag.py`:

```python
# Number of chunks to retrieve
docs_with_scores = db.similarity_search_with_score(
    question,
    k=10  # Increase for more context
)

# Similarity threshold (lower = more similar)
relevant_docs = [doc for doc, score in docs_with_scores if score < 1.5]
```

### Adjust Chunking Strategy

Edit `backend/ingest.py`:

```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Size of each chunk
    chunk_overlap=200     # Overlap between chunks
)
```

## 🛠️ API Endpoints

### GET `/`
Health check endpoint

**Response:**
```json
{
  "message": "PDF RAG API Running"
}
```

### POST `/ask`
Ask a question about the PDF

**Request:**
```json
{
  "question": "Who is Elizabeth Bennet?"
}
```

**Response:**
```json
{
  "question": "Who is Elizabeth Bennet?",
  "answer": "Elizabeth Bennet is a fictional character in Jane Austen's novel Pride and Prejudice..."
}
```

## 📦 Dependencies

- **FastAPI**: Web framework for the API
- **Streamlit**: Frontend UI framework
- **LangChain**: RAG orchestration
- **Mistral AI**: LLM and embeddings
- **ChromaDB**: Vector database
- **PyPDF**: PDF processing

## 🐛 Troubleshooting

### "I could not find this information in the document"

- Ensure the PDF was properly ingested
- Check if the question is relevant to the document content
- Try rephrasing the question
- Increase `k` value in `rag.py` for more context

### ChromaDB Path Issues

- Ensure `persist_directory` in `rag.py` matches `ingest.py`
- Both should use `"chroma_db"` (relative path)

### API Connection Errors

- Verify backend is running on `http://localhost:8000`
- Check firewall settings
- Ensure no other service is using port 8000

## 🔐 Security Notes

- Never commit your `.env` file with API keys
- Keep your Mistral API key secure
- Consider rate limiting for production use

## 📝 Example Questions

For Pride and Prejudice PDF:
- "Who is Elizabeth Bennet?"
- "What is the relationship between Elizabeth and Mr. Darcy?"
- "Describe the Bennet family"
- "What happens at the Netherfield ball?"

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Mistral AI for the LLM and embeddings
- LangChain for RAG framework
- ChromaDB for vector storage
- Jane Austen for Pride and Prejudice

---

**Built with ❤️ using Mistral AI, LangChain, and ChromaDB**