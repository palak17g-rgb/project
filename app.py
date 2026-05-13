import os
import streamlit as st

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# ==========================================
# LOAD ENV VARIABLES
# ==========================================

load_dotenv()

GROQ_API_KEY = os.getenv("api_key")

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Movie RAG Chatbot",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommendation RAG Application")

st.write("Ask anything about movies")

# ==========================================
# LOAD EMBEDDING MODEL
# ==========================================

@st.cache_resource
def load_embedding_model():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings

embedding_model = load_embedding_model()

# ==========================================
# LOAD FAISS DATABASE
# ==========================================

@st.cache_resource
def load_vectorstore():

    vectorstore = FAISS.load_local(
        "faiss_index",
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vectorstore

vectorstore = load_vectorstore()

# ==========================================
# LOAD GROQ MODEL
# ==========================================

@st.cache_resource
def load_llm():



    llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)

    return llm

llm = load_llm()

# ==========================================
# USER INPUT
# ==========================================

query = st.text_input(
    "Enter your question",
    placeholder="Suggest best sci-fi movies"
)

# ==========================================
# RAG PIPELINE
# ==========================================

if query:

    with st.spinner("Searching relevant movies..."):

        # similarity search
        docs = vectorstore.similarity_search(
            query=query,
            k=4
        )

        # retrieved context
        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        # prompt
        prompt = f"""
        You are an intelligent movie recommendation assistant.

        Use the below movie context to answer the user query.

        Context:
        {context}

        User Query:
        {query}

        Give detailed movie recommendations and explanations.
        """

        # LLM response
        response = llm.invoke(prompt)

        # output
        st.subheader("AI Response")

        st.write(response.content)

        # retrieved docs
        with st.expander("Retrieved Documents"):

            for i, doc in enumerate(docs, start=1):

                st.markdown(f"### Document {i}")

                st.write(doc.page_content)

                st.write(doc.metadata)