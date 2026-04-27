from fastapi import FastAPI
from src.ingestion.loader import load_docs
from src.ingestion.splitter import split_docs
from src.retrieval.vectorstore import create_vectorstore
from src.retrieval.hybrid_retriever import hybrid_search
from src.agents.answer_agent import answer

app = FastAPI()

docs = split_docs(load_docs("data/sample.txt"))
vs = create_vectorstore(docs)

@app.get("/ask")
def ask(query: str):
    docs, graph_data = hybrid_search(query, vs.as_retriever())
    return {"answer": answer(query, docs, graph_data), "graph": graph_data}
