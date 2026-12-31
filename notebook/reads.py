import sys
from pathlib import Path
from bson.objectid import ObjectId

notebook_dir = Path(__file__).resolve().parent
if str(notebook_dir) not in sys.path:
    sys.path.insert(0, str(notebook_dir))

from connect import db

libros = db["libros"]

# 1. Encontrar todos los documentos
print("=== Todos los libros ===")
for doc in libros.find():
    print(doc)

# 2. Filtrar por autor
print("\n=== Libros de Gabriel García Márquez ===")
for doc in libros.find({"autor": "Gabriel García Márquez"}):
    print(doc.get("titulo"), "-", doc.get("anio"))

# 3. Operador de comparación: año >= 1950
print("\n=== Libros desde 1950 ===")
for doc in libros.find({"anio": {"$gte": 1950}}):
    print(doc.get("titulo"), "-", doc.get("anio"))

# 4. Buscar por ObjectId (reemplaza por un _id real impreso arriba)
ejemplo_id = "000000000000000000000000"
try:
    doc_id = libros.find_one({"_id": ObjectId(ejemplo_id)})
    print("\n=== Búsqueda por ObjectId ===")
    print(doc_id)
except Exception as e:
    print("\n⚠️ ObjectId de ejemplo no válido:", e)