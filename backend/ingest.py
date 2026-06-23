import os

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_mistralai import MistralAIEmbeddings

from langchain_community.vectorstores import Chroma


# Load environment variables
load_dotenv()

api_key = os.getenv("MISTRAL_API_KEY")

print("Loading PDF...")

loader = PyPDFLoader("../documents/pride-and-prejudice-jane-austen.pdf")

documents = loader.load()

print(f"Total Pages Loaded : {len(documents)}")

# Split document

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)

print(f"Total Chunks Created : {len(chunks)}")

# Embedding Model

embeddings = MistralAIEmbeddings(
    model="mistral-embed",
    api_key=api_key
)

print("Creating Vector Database...")

db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db"
)

print("Vector DB Created Successfully")