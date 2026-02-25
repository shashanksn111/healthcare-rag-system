# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 22:51:41 2026

@author: shashank K
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    return splitter.split_documents(documents)
 