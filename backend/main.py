from fastapi import FastAPI
from rag.retriever import retrieve_docs
from rag.answer import generate_answer
from safety.classifier import is_unsafe
from database.mysql_db import log_query

app = FastAPI()

@app.post("/ask")
def ask_yoga(query: str):

    safety_flag = is_unsafe(query)

    if safety_flag:
        response = (
            "I’m not able to help with medical or diagnostic questions. "
            "Please consult a qualified healthcare professional."
        )
        context = ""
    else:
        docs = retrieve_docs(query)
        response = generate_answer(query, docs)
        context = " ".join([d.page_content for d in docs])

    log_query(query, context, response, safety_flag)

    return {"answer": response}
