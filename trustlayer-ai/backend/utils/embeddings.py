from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed(texts):

    if isinstance(texts, str):
        texts = [texts]

    embeddings = model.encode(texts)

    return embeddings