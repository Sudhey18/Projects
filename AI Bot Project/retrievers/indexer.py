from openai import OpenAI
import numpy as np
import faiss
client = OpenAI(api_key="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")

class VectorStore:
    def __init__(self):
        self.texts = []
        self.urls = []
        self.index = faiss.IndexFlatL2(1536)

    def embed(self, text):
        # Truncate text to avoid exceeding token/context limits (max ~8000 tokens, use ~12000 chars)
        max_chars = 12000
        if len(text) > max_chars:
            text = text[:max_chars]
        response = client.embeddings.create(
            model="text-embedding-ada-002",
            input=[text]
        )
        return np.array(response.data[0].embedding)

    def add(self, text, url):
        embedding = self.embed(text)
        self.index.add(np.array([embedding]))
        self.texts.append(text)
        self.urls.append(url)

    def search(self, query, k=3):
        embedding = self.embed(query)
        D, I = self.index.search(np.array([embedding]), k)
        return [(self.texts[i], self.urls[i]) for i in I[0]]
