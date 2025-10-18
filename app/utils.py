import numpy as np

def generate_embedding(text: str):
    np.random.seed(abs(hash(text)) % (10 ** 6))  
    return np.random.rand(384)

def cosine_similarity(vec1, vec2):
    return float(np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2)))
