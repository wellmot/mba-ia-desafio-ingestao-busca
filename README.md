# Desafio MBA Engenharia de Software com IA - Full Cycle

Ingestão de um PDF em banco vetorial PostgreSQL (pgVector) e busca semântica via CLI, usando LangChain com suporte a OpenAI e Google Gemini como providers de embeddings e LLM.

## Pré-requisitos

- Python 3.11+
- Docker e Docker Compose
- Uma chave de API da OpenAI e/ou uma chave de API do Google (Gemini)

## 1. Criar e ativar o ambiente virtual

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell)**

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

## 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

## 3. Configurar o `.env`

Copie o template e preencha os valores:

```bash
cp .env.example .env
```

Variáveis principais:

| Variável | Descrição |
|---|---|
| `EMBEDDING_PROVIDER` | `openai` ou `gemini` — provider usado para gerar embeddings |
| `LLM_PROVIDER` | `openai` ou `gemini` — provider usado para responder às perguntas |
| `OPENAI_API_KEY` | Chave de API da OpenAI (obrigatória se algum provider estiver como `openai`) |
| `OPENAI_EMBEDDING_MODEL` | Modelo de embeddings da OpenAI (obrigatória; o `.env.example` já vem com `text-embedding-3-small`) |
| `OPENAI_LLM_MODEL` | Modelo de LLM da OpenAI (obrigatória; o `.env.example` já vem com `gpt-5-nano`) |
| `GOOGLE_API_KEY` | Chave de API do Google (obrigatória se algum provider estiver como `gemini`) |
| `GOOGLE_EMBEDDING_MODEL` | Modelo de embeddings do Gemini (obrigatória; o `.env.example` já vem com `models/embedding-001`) |
| `GOOGLE_LLM_MODEL` | Modelo de LLM do Gemini (obrigatória; o `.env.example` já vem com `gemini-2.5-flash-lite`) |
| `DATABASE_URL` | String de conexão do Postgres, ex.: `postgresql+psycopg://postgres:postgres@localhost:5432/rag` |
| `PG_VECTOR_COLLECTION_NAME` | Nome base da coleção no pgVector, ex.: `pdf_documents` |
| `PDF_PATH` | Caminho do PDF a ser ingerido, ex.: `document.pdf` |

Apenas o provider ativo (`EMBEDDING_PROVIDER`/`LLM_PROVIDER`) precisa ter a respectiva chave configurada.

> A coleção efetiva no banco é sufixada com o provider de embedding (ex.: `pdf_documents_openai`, `pdf_documents_gemini`) para não misturar vetores de dimensões diferentes. Se trocar `EMBEDDING_PROVIDER`, execute a ingestão novamente.

## 4. Subir o banco de dados

```bash
docker compose up -d
```

Confirme que o container `postgres_rag` está saudável:

```bash
docker compose ps
```

## 5. Executar a ingestão do PDF

```bash
python src/ingest.py
```

O script lê `PDF_PATH`, divide o conteúdo em chunks de 1000 caracteres com overlap de 150, gera embeddings com o provider configurado e persiste os vetores no Postgres. Reexecutar a ingestão recria a coleção (sem duplicar dados).

## 6. Rodar o chat

```bash
python src/chat.py
```

Exemplo de uso:

```
Faça sua pergunta:
> Qual o faturamento da Empresa SuperTechIABrazil?
PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento foi de 10 milhões de reais.
```

Pergunta fora do contexto do PDF:

```
Faça sua pergunta:
> Qual é a capital da França?
PERGUNTA: Qual é a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```

Para encerrar o chat, digite `sair`, `exit`, `quit` ou pressione `Ctrl+C`.

## Troubleshooting

- **`Arquivo PDF não encontrado`**: confira se `PDF_PATH` no `.env` aponta para um arquivo existente.
- **`DATABASE_URL não configurada`**: preencha a variável no `.env` com a string de conexão do Postgres.
- **`EMBEDDING_PROVIDER inválido` / `LLM_PROVIDER inválido`**: use apenas `openai` ou `gemini`.
- **`OPENAI_API_KEY não configurada` / `GOOGLE_API_KEY não configurada`**: preencha a chave do provider ativo no `.env`.
- **Erro de conexão com o banco**: confirme que `docker compose up -d` está rodando e que o container `postgres_rag` está saudável (`docker compose ps`).
- **Resultados vazios ou irrelevantes no chat**: reexecute `python src/ingest.py` para garantir que a coleção do provider ativo foi populada.
