import faiss
import numpy as np

def create_vector_store(embeddings):
    dimensions = embeddings.shape[1]
    vector_store = faiss.IndexFlatL2(dimensions)
    embeddings = embeddings.astype(np.float32)
    vector_store.add(embeddings)
    return vector_store

def search_vector_store(vector_store, query_embedding, k=2):
    distances, indices = vector_store.search(query_embedding, k)
    return distances, indices

def retrieve_chunks(chunks, indices):
    results = []
    row = indices[0]
    for index in row:
        results.append(chunks[index])
    return results
