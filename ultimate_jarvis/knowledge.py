from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

def load_knowledge():

    embeddings = HuggingFaceEmbeddings()

    vector_db = FAISS.load_local(
        "data/vector_db",
        embeddings
    )

    return vector_db