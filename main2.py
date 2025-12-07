import chromadb
import uuid

chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="policies")

with open("policies.txt","r",encoding="utf-8") as f:
    policies: list[str] = f.read().splitlines()

collection.add(
ids=[str(uuid.uuid4()) for _ in policies],
    documents=policies,
    metadatas=[{"line":line} for line in range(len(policies)) ]
)     

results = collection.query(
    query_texts = [
        "Apa nama desanya ?",
        "Ayah lahir tanggal berapa ?"
    ],
    n_results=3
 )

for i, query_results in enumerate(results["documents"]):
    print(f"\nQuery {i}")
    print("\n".join(query_results))