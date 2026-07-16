import os

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_postgres import PGVector
from langchain_text_splitters import RecursiveCharacterTextSplitter

from providers import get_collection_name, get_embeddings

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")
DATABASE_URL = os.getenv("DATABASE_URL")


def ingest_pdf():
    if not PDF_PATH:
        raise RuntimeError("PDF_PATH não configurada.")
    if not os.path.isfile(PDF_PATH):
        raise RuntimeError(f"Arquivo PDF não encontrado em '{PDF_PATH}'.")
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL não configurada.")

    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_documents(documents)

    collection_name = get_collection_name()

    PGVector.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        collection_name=collection_name,
        connection=DATABASE_URL,
        pre_delete_collection=True,
        use_jsonb=True,
    )

    print(f"Ingestão concluída: {len(chunks)} chunks armazenados na coleção '{collection_name}'.")


if __name__ == "__main__":
    ingest_pdf()
