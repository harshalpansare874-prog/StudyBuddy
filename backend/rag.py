from backend.embeddings import model
from backend.vector_store import search_vector_store, retrieve_chunks, create_vector_store
from backend.embeddings import generate_embeddings
from backend.ingestion import extract_text, chunk_text
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def retrieve_relevant_chunks(query, vector_store, chunks, k=3):
    query_embedding = model.encode(query)
    query_embedding = query_embedding.reshape(1, -1)

    distances, indices = search_vector_store(
        vector_store, query_embedding, k
    )

    retrieved_chunks = retrieve_chunks(chunks, indices)
    return retrieved_chunks


def generate_answer(prompt):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text

def answer_question(query, vector_store, chunks):
    retrieved_chunks = retrieve_relevant_chunks(query, vector_store, chunks)
    text_chunks = []

    for chunk in retrieved_chunks:
        text_chunks.append(f"[PAGE {chunk['page']}]\n{chunk['text']}")

    combined_chunks = "\n\n".join(text_chunks)

    prompt = f"""SYSTEM INSTRUCTIONS:
    You are a study assistant.
    Answer questions using ONLY the provided context.
    Cite the page number for each factual answer using [PAGE N].
    If the answer is not available in the context, say so.

    CONTEXT:
    {combined_chunks}

    QUESTION:
    {query}"""

    solution = generate_answer(prompt)
    return solution

def process_document(pdf_bytes):
    extracted_text = extract_text(pdf_bytes)

    if not extracted_text:
        raise ValueError("No extractable text found in the PDF.")

    chunked_text = chunk_text(extracted_text)
    embeddings = generate_embeddings(chunked_text)
    vector_store = create_vector_store(embeddings)
    return chunked_text, vector_store



