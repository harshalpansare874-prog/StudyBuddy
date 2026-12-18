from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def generate_embeddings(chunks):
    chunk_list = []
    for chunk in chunks:
        chunk_list.append(chunk["text"])
    encodings = model.encode(chunk_list)

    return encodings
