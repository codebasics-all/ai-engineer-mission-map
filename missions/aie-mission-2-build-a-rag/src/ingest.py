"""Step 1: load PDFs, chunk them, embed them and store them in Chroma.
Run: python src/ingest.py
"""
from config import DOCS, DB_DIR
from access import DEPT_BY_DOC
from langchain_community.document_loaders import PyPDFLoader

def load_documents():
    docs = []
    for pdf in sorted(DOCS.glob("*.pdf")):
        for page in PyPDFLoader(str(pdf)).load():
            page.metadata["source"] = pdf.name
            page.metadata["department"] = DEPT_BY_DOC[pdf.name]  # needed for access control
            docs.append(page)
    return docs

def chunk(docs):
    # TODO: split pages into chunks. Try RecursiveCharacterTextSplitter.
    # Experiment with chunk_size (300 to 1000) and chunk_overlap (0 to 150).
    # Write down which setting scored best on eval_questions.csv. Interviewers will ask.
    raise NotImplementedError

def build_index(chunks):
    # TODO: embed chunks and persist them in Chroma at DB_DIR.
    # Keep the 'source', 'page' and 'department' metadata on every chunk.
    raise NotImplementedError

if __name__ == "__main__":
    pages = load_documents()
    print(f"Loaded {len(pages)} pages from {DOCS}")
    build_index(chunk(pages))
