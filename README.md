# docs-qa-rag

## Description
**Status:** Early development

A question-answering API for a set of documents. When you ask it a question, it finds the most relevant passages in the given document(s) and gives them to an LLM, which outputs the answer. This approach is called retrieval-augmented generation (RAG). Built with FastAPI, Postgres (pgvector), and Docker Compose.

## Requirements
Docker Desktop

## Setup

### 1. Set env variables
Open terminal, navigate to the project folder, and run:

```bash
cp .env.example .env
```

In the new `.env` file, replace `changeme` in `POSTGRES_PASSWORD` and `DATABASE_URL` with a real password. It must be the same password for both. You can use the following command to generate your own password:

```bash
openssl rand -hex 16
```

### 2. Start the app
Run:

```bash
docker compose up --build
```

To check that the app is running and connected to the database, open a new terminal and run:

```bash
curl http://localhost:8000/health
```

It should return:

```json
{"database":"ok"}
```

## Stopping
To stop the containers, use Ctrl+C in the terminal running `docker compose up`. To remove them as well, run:

```bash
docker compose down
```

Your database is kept in a Docker volume, so it's still there the next time you run `docker compose up`. To delete the database as well, run:

```bash
docker compose down -v
```

## Author
Justin Kim
