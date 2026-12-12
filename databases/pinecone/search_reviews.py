import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()

# Database Connections

mongo = MongoClient(os.getenv("MONGO_URI"))
db = mongo[os.getenv("MONGO_DB")]

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.index(os.getenv("PINECONE_INDEX"))

model = SentenceTransformer(
    os.getenv("EMBEDDING_MODEL"),
    device="cpu"
)

# Semantic Review Search

def search_reviews(text, target_type=None, min_rating=None):

    vector = model.encode(
        text,
        normalize_embeddings=True
    ).tolist()

    filters = {}

    if target_type:
        filters["target_type"] = {"$eq": target_type}

    if min_rating is not None:
        filters["rating"] = {"$gte": min_rating}

    params = {
        "vector": vector,
        "top_k": 3,
        "include_metadata": True,
        "namespace": "visitor-reviews"
    }

    if filters:
        params["filter"] = filters

    results = index.query(**params)

    print("\nSearch:", text)
    print("-" * 50)

    for match in results.matches:

        metadata = match.metadata
        target_id = metadata["target_id"]
        kind = metadata["target_type"]

        if kind == "site":
            target = db.sites.find_one({"_id": target_id})
        else:
            target = db.providers.find_one({"_id": target_id})

        name = target.get("name", target_id) if target else target_id

        print("Review ID:", match.id)
        print("Name:", name)
        print("Type:", kind)
        print("Rating:", metadata["rating"])
        print("Comment:", metadata["comment"])
        print("Similarity:", round(match.score, 4))
        print("-" * 30)


# Q1. Search Visitor Experiences

search_reviews(
    "Traditional markets and historical architecture"
)

# Q2. Arabic Semantic Search

search_reviews(
    "زيارة أماكن دينية وتاريخية"
)

# Q3. Find Recommended Guides

search_reviews(
    "A guide who explains history clearly",
    target_type="guide"
)

# Q4. Search with Multiple Filters

search_reviews(
    "Historical places",
    target_type="site",
    min_rating=4
)

mongo.close()