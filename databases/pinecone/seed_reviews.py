import os

from dotenv import load_dotenv
from pymongo import MongoClient
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()

# 1. Connect to MongoDB

mongo = MongoClient(os.getenv("MONGO_URI"))
db = mongo[os.getenv("MONGO_DB")]

reviews = list(db.reviews.find())

print("MongoDB Reviews:", len(reviews))

# 2. Connect to Pinecone

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.index(os.getenv("PINECONE_INDEX"))

# 3. Load Embedding Model

model = SentenceTransformer(
    os.getenv("EMBEDDING_MODEL"),
    device="cpu"
)

# 4. Generate Review Vectors

vectors = []

for review in reviews:

    review_id = str(review["_id"])
    comment = str(review.get("comment", "")).strip()

    if not comment:
        print("Skipped empty review:", review_id)
        continue

    embedding = model.encode(
        comment,
        normalize_embeddings=True
    ).tolist()

    vectors.append({
        "id": review_id,
        "values": embedding,
        "metadata": {
            "target_id": str(review["target_id"]),
            "target_type": str(review["target_type"]),
            "rating": int(review["rating"]),
            "comment": comment
        }
    })

    print("Review vector generated:", review_id)

# 5. Store Review Vectors

if vectors:

    response = index.upsert(
        vectors=vectors,
        namespace="visitor-reviews"
    )

    print("Upserted reviews:", response.upserted_count)

# 6. Verify

print(index.describe_index_stats())

mongo.close()