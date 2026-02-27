import os
import chromadb
import requests
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
#from openai import OpenAI
from sentence_transformers import SentenceTransformer #added
from dotenv import load_dotenv
from prompts import FEYNMAN_PROMPT

load_dotenv()

#client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

#claude config
API_KEY = os.getenv("CRED_EX_API_KEY") or os.getenv("OPENAI_API_KEY")
BASE_URL = os.getenv("CRED_EX_BASE_URL", "https://beta-llm.credex.rocks/v1")
CLAUDE_URL= f"{BASE_URL.rstrip('/')}/chat/completions"                          #added

if not API_KEY:
    raise RuntimeError("CRED_EX_API_KEY or OPENAI_API_KEY not set") #added

# vector db
chroma = chromadb.PersistentClient(path="vectorstore")
collection = chroma.get_or_create_collection("readpath_docs")

#embedding model (local, free)
model= SentenceTransformer('all-MiniLM-L6-v2') #added

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=900,
    chunk_overlap=120
)


def load_pdf(filepath):
    reader = PdfReader(filepath)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

''' 
# ---------- EMBEDDING HELPER ----------
def embed_texts(texts):
    """
    Takes list of strings -> returns list of vectors
    """
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    return [item.embedding for item in response.data]
''' 

# ---------- ADD DOCUMENT ----------
def add_document(filepath, doc_name):
    text = load_pdf(filepath)
    chunks = text_splitter.split_text(text)

    vectors = model.encode(chunks).tolist()

    ids = [f"{doc_name}_{i}" for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=vectors,
        metadatas=[{"source": doc_name}] * len(chunks)
    )

    return len(chunks)


# ---------- RETRIEVE ----------
def retrieve(query, k=4):
    query_vec = model.encode([query]).tolist()[0]

    results = collection.query(
        query_embeddings=[query_vec],
        n_results=k
    )

    return results["documents"][0]


# ---------- ASK LLM ----------
def ask_llm(question, context, mode="student"):
    prompt = FEYNMAN_PROMPT.format(
        question=question,
        context=context,
        mode=mode
    )

    headers={
        "Authorization": f"Bearer {API_KEY}"
    }

    payload={
        "model": "claude-3-5-haiku-latest",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3,
        "max_tokens": 400
    }

    response = requests.post(CLAUDE_URL, headers=headers, json=payload, timeout=25)
    data= response.json()
    ''' 
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=400
    )
    '''


    # Debug print
    print("LLM RESPONSE:", data)

    # If API returned error
    if "error" in data:
        raise RuntimeError(data["error"])

    # Normal response structure

    return data["choices"][0]["message"]["content"]     