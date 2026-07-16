import os

from dotenv import load_dotenv
from langchain_postgres import PGVector

from providers import get_collection_name, get_embeddings, get_llm

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def search_prompt(question=None):
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL não configurada.")

    vectorstore = PGVector(
        embeddings=get_embeddings(),
        collection_name=get_collection_name(),
        connection=DATABASE_URL,
        use_jsonb=True,
    )
    llm = get_llm()

    def chain(user_question):
        results = vectorstore.similarity_search_with_score(user_question, k=10)
        contexto = "\n\n".join(doc.page_content for doc, _score in results)
        prompt = PROMPT_TEMPLATE.format(contexto=contexto, pergunta=user_question)
        response = llm.invoke(prompt)
        return response.content

    if question is not None:
        return chain(question)

    return chain
