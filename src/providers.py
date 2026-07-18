import os

from dotenv import load_dotenv

load_dotenv()


def get_embeddings():
    provider = (os.getenv("EMBEDDING_PROVIDER") or "").lower()

    if provider == "openai":
        from langchain_openai import OpenAIEmbeddings

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY não configurada para EMBEDDING_PROVIDER=openai.")
        return OpenAIEmbeddings(model=os.getenv("OPENAI_EMBEDDING_MODEL"), api_key=api_key)

    if provider == "gemini":
        from langchain_google_genai import GoogleGenerativeAIEmbeddings

        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("GOOGLE_API_KEY não configurada para EMBEDDING_PROVIDER=gemini.")
        return GoogleGenerativeAIEmbeddings(model=os.getenv("GOOGLE_EMBEDDING_MODEL"), google_api_key=api_key)

    raise RuntimeError(f"EMBEDDING_PROVIDER inválido: '{os.getenv('EMBEDDING_PROVIDER')}'. Use 'openai' ou 'gemini'.")


def get_llm():
    provider = (os.getenv("LLM_PROVIDER") or "").lower()

    if provider == "openai":
        from langchain_openai import ChatOpenAI

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY não configurada para LLM_PROVIDER=openai.")
        return ChatOpenAI(model=os.getenv("OPENAI_LLM_MODEL"), api_key=api_key)

    if provider == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI

        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("GOOGLE_API_KEY não configurada para LLM_PROVIDER=gemini.")
        return ChatGoogleGenerativeAI(model=os.getenv("GOOGLE_LLM_MODEL"), google_api_key=api_key)

    raise RuntimeError(f"LLM_PROVIDER inválido: '{os.getenv('LLM_PROVIDER')}'. Use 'openai' ou 'gemini'.")


def get_collection_name():
    collection = os.getenv("PG_VECTOR_COLLECTION_NAME")
    if not collection:
        raise RuntimeError("PG_VECTOR_COLLECTION_NAME não configurada.")
    return f"{collection}_{(os.getenv('EMBEDDING_PROVIDER') or '').lower()}"
