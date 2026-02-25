# -*- coding: utf-8 -*-
"""
Created on Fri Feb 20 22:27:52 2026

@author: shashank K
"""

# from langchain_community.vectorstores import FAISS
# from langchain_community.embeddings import HuggingFaceEmbeddings

# # Load embedding model (must match ingestion model)
# embeddings = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )

# # Load saved FAISS index
# vector_store = FAISS.load_local(
#     "data/processed/faiss_index",
#     embeddings,
#     allow_dangerous_deserialization=True
# )

# def ask_question(query):
#     results = vector_store.similarity_search(query, k=3)
    
#     print("\nTop Relevant Chunks:\n")
#     for i, doc in enumerate(results):
#         print(f"Result {i+1}:")
#         print(doc.page_content)
#         print("-" * 80)

# if __name__ == "__main__":
#     user_query = input("Ask a medical question: ")
#     # ask_question(user_query)



from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import OllamaLLM

# Load embeddings (must match ingestion)
embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

# Load FAISS
vector_store = FAISS.load_local(
    "data/processed/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# Load local LLM
llm = OllamaLLM(model="mistral")

def ask_question(query):
    # Retrieve relevant docs
    docs = vector_store.similarity_search(query, k=3)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a medical assistant.
Use the context below to answer the question clearly.

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)
    print("\nFinal Answer:\n")
    print(response)

if __name__ == "__main__":
    user_query = input("Ask a medical question: ")
    ask_question(user_query)
