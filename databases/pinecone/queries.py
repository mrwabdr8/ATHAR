import os
from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()

# Connect to Pinecone

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.index(os.getenv("PINECONE_INDEX"))

# Load Embedding Model

model = SentenceTransformer(
    os.getenv("EMBEDDING_MODEL"),
    device="cpu"
)

# Semantic Search Function

def search(text, city_id=None, top_k=3):

    vector = model.encode(
        text,
        normalize_embeddings=True
    ).tolist()

    params = {
        "vector": vector,
        "top_k": top_k,
        "include_metadata": True,
        "namespace": "heritage-sites"
    }

    if city_id:
        params["filter"] = {
            "city_id": {"$eq": city_id}
        }

    results = index.query(**params)

    print("\nSearch:", text)
    print("-" * 50)

    for match in results.matches:
        print("ID:", match.id)
        print("Name:", match.metadata.get("name"))
        print("City:", match.metadata.get("city_id"))
        print("Score:", round(match.score, 4))
        print("-" * 30)


# Query 1: English Search

search("Historical places with traditional markets")

# Query 2: Arabic Search

search("أماكن تاريخية وأسواق شعبية")

# Query 3: Religious Heritage

search("Ancient religious heritage sites")

# Query 4: Archaeological Sites

search("Ancient ruins and archaeological sites")

# Query 5: Semantic Search with Metadata Filter

search("Historical places", city_id="C001")

# Query 6: Interactive Search

while True:

    text = input("\nEnter your search or exit: ")

    if text.lower().strip() == "exit":
        break

    if text.strip():
        search(text)