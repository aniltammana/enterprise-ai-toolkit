# Enterprise AI Toolkit

A small Python toolkit for experimenting with retrieval-augmented generation using Anthropic and OpenAI. Retrieval uses word-frequency similarity and does not require a vector database.

## Getting started

Python 3.10 or later.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs to try the API.

```sh
curl -X POST http://127.0.0.1:8000/retrieve -H 'Content-Type: application/json' -d '{"question":"apple","documents":["apple fruit","banana"]}'
```

The `/retrieve` endpoint needs no credentials. For `/answer`, set `ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL`, or `OPENAI_API_KEY` and `OPENAI_MODEL`, and specify the provider in the request. Provider requests may incur charges and transmit retrieved documents. Do not submit confidential information.

## Tests

```sh
python -m unittest discover -s tests
```

## Limitations

This is a local development prototype. Authentication, persistent storage, rate limiting and robust prompt-injection defenses are not included. Live provider requests need separate testing.

## Roadmap

- Embedding-based retrieval
- Document connectors
- Evaluation utilities
- Agent tools

Issues and contributions are welcome.
