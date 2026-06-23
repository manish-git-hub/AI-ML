import os

from dotenv import load_dotenv

from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from langchain_chroma import Chroma

load_dotenv()

api_key = os.getenv("MISTRAL_API_KEY")

# Embedding Model
embeddings = MistralAIEmbeddings(
    model="mistral-embed",
    api_key=api_key
)

# Chat Model
llm = ChatMistralAI(
    model_name="mistral-small-latest",
    api_key=api_key
)

# Chroma DB
db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

def get_answer(question):
    """
    Get answer from the RAG system with improved retrieval.
    """
    # Retrieve more documents with similarity scores
    docs_with_scores = db.similarity_search_with_score(
        question,
        k=10  # Increased from 5 to get more context
    )
    
    # Filter by similarity threshold (lower score = more similar)
    # Chroma uses L2 distance, so lower is better
    relevant_docs = [doc for doc, score in docs_with_scores if score < 1.5]
    
    # If no relevant docs found, use top 5 anyway
    if not relevant_docs:
        relevant_docs = [doc for doc, score in docs_with_scores[:5]]
    
    context = "\n\n".join(
        [doc.page_content for doc in relevant_docs]
    )

    prompt = f"""
You are a PDF Question Answering Assistant for Pride and Prejudice by Jane Austen.

Answer ONLY using the provided context below.

IMPORTANT: 
- Be flexible with name spellings (e.g., "alizabeth" = "Elizabeth", "Darcy" = "Mr. Darcy")
- Look for character names, relationships, and descriptions in the context
- If the exact spelling differs slightly, still provide the answer if you can identify the character

If you cannot find relevant information in the context, say:
'I could not find this information in the document.'

Context:
{context}

Question:
{question}

Answer:"""

    response = llm.invoke(prompt)
    
    return response.content

# Made with Bob
