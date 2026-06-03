import os
import time
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

# Load environment variables
load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")
index_name = os.getenv("PINECONE_INDEX_NAME")

if not api_key or not index_name:
    print("Error: PINECONE_API_KEY or PINECONE_INDEX_NAME not found in .env")
    exit(1)

print(f"Initializing Pinecone client...")
pc = Pinecone(api_key=api_key)

print(f"Checking existing indexes...")
indexes = pc.list_indexes()
index_names = [idx.name for idx in indexes]

if index_name in index_names:
    print(f"Deleting existing index '{index_name}' (dimension 1536)...")
    pc.delete_index(index_name)
    # Wait for deletion to complete
    while index_name in [idx.name for idx in pc.list_indexes()]:
        print("Waiting for deletion to complete...")
        time.sleep(2)
    print("Index deleted successfully.")

print(f"Creating new index '{index_name}' with dimension 768 for Google Gemini embeddings...")
pc.create_index(
    name=index_name,
    dimension=768,
    metric="cosine",
    spec=ServerlessSpec(
        cloud="aws",
        region="us-east-1"
    )
)

# Wait for index to be ready
print("Waiting for index to be ready...")
while True:
    status = pc.describe_index(index_name).status
    if status.get("ready"):
        print("Index is ready!")
        break
    print("Not ready yet. Checking again in 5 seconds...")
    time.sleep(5)

print("Pinecone index successfully recreated with 768 dimensions!")
