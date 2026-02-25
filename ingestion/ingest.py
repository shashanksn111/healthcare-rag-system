# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 23:04:19 2026

@author: shashank K
"""


import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings

from chunking import chunk_documents

load_dotenv()

DATA_PATH = "data/raw"

def load_documents():
    docs = []
    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(DATA_PATH, file))
            docs.extend(loader.load())
    return docs

def create_vector_store():
    documents = load_documents()
    chunks = chunk_documents(documents)

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vector_store = FAISS.from_documents(chunks, embeddings)

    vector_store.save_local("data/processed/faiss_index")

if __name__ == "__main__":
    create_vector_store()
