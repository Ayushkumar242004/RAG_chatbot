from sentence_transformers import SentenceTransformer

# Load model once (important)
model = SentenceTransformer('all-MiniLM-L6-v2')


def generate_embeddings(chunks):
    """
    Input: list of text chunks
    Output: list of embeddings
    """
    texts = [
        chunk["text"] if isinstance(chunk, dict) else chunk
        for chunk in chunks
    ]

    embeddings = model.encode(texts, show_progress_bar=True)

    return embeddings