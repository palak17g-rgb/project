import pandas as pd

from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# ==========================================
# CSV FILE PATH
# ==========================================

CSV_PATH = "IMDB-Movie-Data.csv"

# ==========================================
# LOAD CSV
# ==========================================

df = pd.read_csv(CSV_PATH)

print(f"Loaded {len(df)} rows from CSV")

# ==========================================
# CREATE DOCUMENTS
# ==========================================

documents = []

for _, row in df.iterrows():

    movie_text = f"""
    Movie Title: {row['Title']}

    Genre: {row['Genre']}

    Description:
    {row['Description']}

    Director:
    {row['Director']}

    Actors:
    {row['Actors']}

    Release Year:
    {row['Year']}

    Runtime:
    {row['Runtime (Minutes)']} minutes

    Rating:
    {row['Rating']}

    Votes:
    {row['Votes']}

    Revenue:
    {row['Revenue (Millions)']} Million

    Metascore:
    {row['Metascore']}
    """

    document = Document(
        page_content=movie_text,
        metadata={
            "title": row["Title"],
            "genre": row["Genre"],
            "year": row["Year"],
            "rating": row["Rating"]
        }
    )

    documents.append(document)

print(f"Created {len(documents)} documents")

# ==========================================
# LOAD HUGGINGFACE EMBEDDING MODEL
# ==========================================

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded")

# ==========================================
# CREATE FAISS VECTOR DATABASE
# ==========================================

vectorstore = FAISS.from_documents(
    documents=documents,
    embedding=embedding_model
)

# ==========================================
# SAVE FAISS INDEX
# ==========================================

vectorstore.save_local("faiss_index")

print("FAISS vector database created successfully")