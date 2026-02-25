# 🏥 Healthcare RAG System

A production-ready Retrieval-Augmented Generation (RAG) system designed to provide accurate and context-aware answers from large healthcare document collections using semantic search and large language models.

##  📌 Problem Statement

Healthcare professionals and patients often require quick and reliable answers from large volumes of medical documents such as clinical guidelines, research papers, reports, and prescriptions.

Manually searching through these documents is time-consuming and inefficient.

Traditional keyword-based search systems fail to understand semantic meaning and contextual relevance, often resulting in incomplete or irrelevant results.

At the same time, directly querying large language models without grounding them in trusted documents can lead to hallucinated or unreliable medical responses.

* There is a need for a system that can:
* Understand natural language queries
* Retrieve contextually relevant medical information
* Provide accurate, grounded responses
* Minimize hallucination risks
* Scale efficiently for large document collections


## 💡 Solution Overview

This project implements a Retrieval-Augmented Generation (RAG) pipeline that combines semantic embeddings, vector similarity search, and a large language model to generate reliable answers.

Instead of directly asking the language model, the system:

- Converts medical documents into vector embeddings  
- Stores them inside a FAISS vector index  
- Converts the user query into an embedding  
- Retrieves the top relevant document chunks  
- Sends retrieved context along with the query to the language model  
- Generates a response grounded in actual document content  

This significantly improves answer accuracy and reduces hallucination compared to standalone LLM systems.

---

## 🏗 Architecture Flow

User Query  
↓  
Query Embedding  
↓  
FAISS Vector Search  
↓  
Top-K Relevant Chunks  
↓  
Language Model (Context + Query)  
↓  
Final Response

---

## 🛠 Tech Stack

- Python  
- FastAPI  
- FAISS (Vector Similarity Search)  
- Large Language Model API  
- Docker  
- AWS EC2  

---

## 📂 Project Structure

- app.py – FastAPI application and API endpoints  
- query.py – Retrieval and response generation pipeline  
- ingestion/ – Document processing and embedding logic  
- requirements.txt – Project dependencies  
- Dockerfile – Container configuration  
- README.md – Documentation  

---

## 🚀 How to Run Locally

1. Clone the repository  
2. Install dependencies using: `pip install -r requirements.txt`  
3. Start the application using: `uvicorn app:app --reload`  
4. Access the API at: `http://127.0.0.1:8000`  

---

## 🐳 Running with Docker

1. Build the Docker image  
2. Run the container and map port 8000  
3. Access the API through your browser or API client  

---

## 🔍 Key Features

- Semantic document retrieval using embeddings  
- Efficient similarity search with FAISS  
- Context-grounded response generation  
- Reduced LLM hallucination  
- Scalable architecture  
- Containerized and deployment-ready  

---

## 🎯 Use Cases

- Clinical guideline assistance  
- Research paper Q&A  
- Healthcare chatbot backend  
- Hospital internal knowledge base  

---

## ⚠ Disclaimer

This project is developed for educational and research purposes. It is not intended to replace professional medical advice.

---

## 👨‍💻 Author

**Shashank S**  
Machine Learning Engineer | Generative AI Enthusiast  

This project was designed and implemented end-to-end, including document ingestion, vector indexing, retrieval pipeline, and API deployment.
