import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_google_genai import ChatGoogleGenerativeAI , GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter

import os
import asyncio
load_dotenv()

try:
    asyncio.get_running_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

os.environ['GOOGLE_API_KEY'] = os.getenv('GOOGLE_API_KEY')



# Streamlit UI
st.title("PDF Q&A Chatbot with Google Generative AI")
pdf_file = st.file_uploader("Upload a PDF", type=["pdf"])

if pdf_file:
    with open("uploaded.pdf", "wb") as f:
        f.write(pdf_file.read())
    loader = PyPDFLoader("uploaded.pdf")
    docs = loader.load()

    documents = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)

    # Embedding and Vector DB
    embeddings = GoogleGenerativeAIEmbeddings(model="embedding-001")
    db = FAISS.from_documents(documents, embeddings)
    retriever = db.as_retriever()

    # LLM and Prompt
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    prompt = ChatPromptTemplate.from_template("""
    Answer the following question based only on the provided context.\nThink step by step before providing a detailed answer.\n<context>\n{context}\n</context>\nQuestion: {input}""")
    document_chain = create_stuff_documents_chain(llm, prompt)
    retrieval_chain = create_retrieval_chain(retriever, document_chain)

    # Chat UI
    user_question = st.text_input("Ask a question about your PDF:")
    if user_question:
        response = retrieval_chain.invoke({"input": user_question})
        st.write(response.get('answer', 'No answer found.'))
