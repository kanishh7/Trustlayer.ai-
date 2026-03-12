from sklearn.metrics.pairwise import cosine_similarity
from app.utils.embeddings import embed

def grounding_score(output, sources):

    if not sources:
        return 0.0

    output_embedding = embed([output])
    source_embeddings = embed(sources)

    similarities = cosine_similarity(output_embedding, source_embeddings)

    score = max(similarities[0])

    return float(score)