from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    device="cpu"
)

text = "Historical places in Palestine"

vector = model.encode(text, normalize_embeddings=True)

print("Model loaded successfully")
print("Embedding dimension:", len(vector))
print("First 10 values:", vector[:10])