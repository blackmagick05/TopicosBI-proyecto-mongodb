import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI") or os.getenv("MONGODB_URI") or "mongodb://localhost:27017"
DB_NAME = os.getenv("MONGO_DB") or os.getenv("MONGODB_NAME") or "biblioteca27"

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client[DB_NAME]

if __name__ == "__main__":
    try:
        client.admin.command("ping")
        print(f"Conectado a MongoDB -> BD: {DB_NAME}")
        print("Colecciones existentes:", db.list_collection_names())
    except Exception as e:
        print(f"Error de conexión a MongoDB: {e}")