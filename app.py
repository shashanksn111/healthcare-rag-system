# -*- coding: utf-8 -*-
"""
Created on Sat Feb 21 19:14:18 2026

@author: shashank K
"""

from fastapi import FastAPI
from pydantic import BaseModel

from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import OllamaLLM

# Initialize FastAPI
app = FastAPI()

# Load embeddings
embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )
# Load FAISS index
vector_store = FAISS.load_local(
    "data/processed/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# Load local LLM
llm = OllamaLLM(model="mistral")

# Request schema
class QueryRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QueryRequest):
    docs = vector_store.similarity_search(request.question, k=3)
    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a medical assistant.
Use the context below to answer clearly and concisely.

Context:
{context}

Question:
{request.question}

Answer:
"""

    response = llm.invoke(prompt)

    return {
        "question": request.question,
        "answer": response
    }
