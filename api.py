from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from toolkit import answer, retrieve

app = FastAPI(title='Enterprise AI Toolkit')


class Query(BaseModel):
    question: str = Field(min_length=1, max_length=4000)
    documents: list[str] = Field(max_length=100)
    provider: Literal['anthropic', 'openai'] = 'anthropic'


@app.post('/retrieve')
def search(body: Query):
    return {'context': retrieve(body.question, body.documents)}


@app.post('/answer')
def generate(body: Query):
    try:
        return answer(body.question, body.documents, body.provider)
    except Exception:
        raise HTTPException(502, 'Provider request failed; check configuration')
