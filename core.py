# My first week AI logic

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
def semantic_similarity(word1, word2):
    vector1 = model.encode([word1])
    vector2 = model.encode([word2])

    score = cosine_similarity(vector1, vector2)[0][0]
    return round(score * 100, 2)
if __name__ == "__main__":
    print("knowledge ↔ المعرفة:",
          semantic_similarity("knowledge", "المعرفة"))

    print("knowledge ↔ banana:",
          semantic_similarity("knowledge", "banana"))
