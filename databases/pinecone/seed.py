import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()

# 1. Connect to MongoDB

mongo = MongoClient(os.getenv("MONGO_URI"))
db = mongo[os.getenv("MONGO_DB")]

sites = list(db.sites.find())

print("MongoDB Sites:", len(sites))

# 2. Connect to Pinecone

pc = Pinecone(
    api_key=os.getenv("PINECONE_API_KEY")
)

index = pc.index(os.getenv("PINECONE_INDEX"))

# 3. Load Embedding Model

model = SentenceTransformer(
    os.getenv("EMBEDDING_MODEL"),
    device="cpu"
)

# 4. Generate Vectors

vectors = []

for site in sites:

    site_id = str(site["_id"])

    name = str(site.get("name", ""))

    description = str(site.get("description", ""))

    description_en = str(site.get("description_en", ""))

    description_ar = str(site.get("description_ar", ""))

    category = str(site.get("category", ""))

    text = f"{name} {category} {description} {description_en} {description_ar}"

    embedding = model.encode(
        text,
        normalize_embeddings=True
    ).tolist()

    vectors.append({
        "id": site_id,
        "values": embedding,
        "metadata": {
            "name": name,
            "city_id": str(site.get("city_id", "")),
            "category": category,
            "text": text
        }
    })

    print("Vector generated:", site_id)

# 5. Insert Vectors into Pinecone

response = index.upsert(
    vectors=vectors,
    namespace="heritage-sites"
)

print("Upserted vectors:", response.upserted_count)

# 6. Verify Index

print(index.describe_index_stats())

mongo.close()