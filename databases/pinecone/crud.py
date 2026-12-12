import os
import time
from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.index(os.getenv("PINECONE_INDEX"))

model = SentenceTransformer(
    os.getenv("EMBEDDING_MODEL"),
    device="cpu"
)

namespace = "athar-test"
test_id = "TEST_VECTOR"

# Verify changes

def verify(condition):
    for _ in range(30):
        result = index.fetch(
            ids=[test_id],
            namespace=namespace
        )

        record = result.vectors.get(test_id)

        if condition(record):
            return record

        time.sleep(2)

    raise RuntimeError("Verification failed")


# 1. CREATE

text = "Historical heritage site"

vector = model.encode(
    text,
    normalize_embeddings=True
).tolist()

index.upsert(
    vectors=[{
        "id": test_id,
        "values": vector,
        "metadata": {
            "name": "Test Heritage Site",
            "text": text
        }
    }],
    namespace=namespace
)

verify(lambda r: r is not None)
print("CREATE: Successful")


# 2. READ

record = verify(lambda r: r is not None)

print("READ:", record.metadata)
print("Dimensions:", len(record.values))


# 3. UPDATE

new_text = "Ancient archaeological site"

new_vector = model.encode(
    new_text,
    normalize_embeddings=True
).tolist()

index.update(
    id=test_id,
    values=new_vector,
    set_metadata={
        "name": "Updated Heritage Site",
        "text": new_text
    },
    namespace=namespace
)

record = verify(
    lambda r: r is not None
    and r.metadata.get("name") == "Updated Heritage Site"
)

print("UPDATE:", record.metadata)


# 4. DELETE

index.delete(
    ids=[test_id],
    namespace=namespace
)

verify(lambda r: r is None)

print("DELETE: Successful")
print("Remaining test vectors: 0")