from fastapi import FastAPI, UploadFile, Form
from rag_pipeline import add_document, retrieve, ask_llm
import shutil
import os

app = FastAPI()

os.makedirs("data/docs", exist_ok=True)


@app.post("/upload")
async def upload_pdf(file: UploadFile):
    #save_path = os.path.join("data/docs", file.filename)
    path= f"data/docs/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())

    chunks = add_document(path, file.filename)

    return {"message": "uploaded", "chunks": chunks}


@app.post("/ask")
async def ask(
    question: str = Form(...),
    mode: str = Form("student")
):
    context = retrieve(question)
    answer = ask_llm(question, "\n".join(context), mode)
    return {"answer": answer}
