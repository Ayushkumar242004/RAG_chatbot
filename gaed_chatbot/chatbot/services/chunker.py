# def chunk_text(text, chunk_size=300, overlap=50):
#     words = text.split()
#     chunks = []

#     start = 0
#     while start < len(words):
#         end = start + chunk_size
#         chunk_words = words[start:end]

#         chunk = " ".join(chunk_words)
#         chunks.append(chunk)

#         start += chunk_size - overlap

#     return chunks
def chunk_text(text, chunk_size=300, overlap=50):
    words = text.split()
    chunks = []

    start = 0
    chunk_id = 0

    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]

        chunk = " ".join(chunk_words)

        chunks.append({
            "id": chunk_id,
            "text": chunk,
            "source": "sample.pdf"
        })

        chunk_id += 1
        start += chunk_size - overlap

    return chunks