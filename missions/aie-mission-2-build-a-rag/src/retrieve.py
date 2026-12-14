"""Step 2: retrieve only what the user is allowed to see, then answer with citations."""
from access import allowed_departments

SYSTEM_PROMPT = """You answer questions using ONLY the context below.
Cite every fact as [source.pdf p.N].
If the context does not contain the answer, reply exactly: I don't know.
"""

def retrieve(question: str, role: str, k: int = 4):
    depts = allowed_departments(role)
    # TODO: query Chroma with a metadata filter so only chunks whose
    # 'department' is in depts can be returned. Filtering AFTER retrieval is a leak risk. Why?
    raise NotImplementedError

def answer(question: str, role: str) -> dict:
    chunks = retrieve(question, role)
    if not chunks:
        return {"answer": "I don't know.", "sources": []}
    # TODO: build the prompt with SYSTEM_PROMPT + chunks, call your LLM,
    # return {"answer": ..., "sources": ["file.pdf p.2", ...]}
    raise NotImplementedError
