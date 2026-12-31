from pathlib import Path
import sys

notebook_dir = Path(__file__).resolve().parent
if str(notebook_dir) not in sys.path:
    sys.path.insert(0, str(notebook_dir))

from connect import db

libros = db["libros"]

# 1. Operadores lógicos
print("=== $and implícito (Cervantes <= 1615) ===")
for doc in libros.find({"autor": "Cervantes", "anio": {"$lte": 1615}}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n=== $or (Cervantes o anio >= 1900) ===")
for doc in libros.find({"$or": [{"autor": "Cervantes"}, {"anio": {"$gte": 1900}}]}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n=== $not (anio < 2000) ===")
for doc in libros.find({"anio": {"$not": {"$gte": 2000}}}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n=== $nor (no anio < 1500 ni stock == 0) ===")
for doc in libros.find({"$nor": [{"anio": {"$lt": 1500}}, {"stock": 0}]}):
    print(doc.get("titulo"), doc.get("anio"))

# 2. Arrays y subdocumentos
print("\n=== Arrays: $all ===")
for doc in libros.find({"categorias": {"$all": ["novela", "realismo mágico"]}}):
    print(doc.get("titulo"))

print("\n=== Arrays: $size == 2 ===")
for doc in libros.find({"categorias": {"$size": 2}}):
    print(doc.get("titulo"), doc.get("categorias"))

print("\n=== Arrays: $elemMatch ===")
for doc in libros.find({"reseñas": {"$elemMatch": {"usuario": "juan", "puntos": {"$gte": 4}}}}):
    print(doc.get("titulo"))

print("\n=== Documento embebido (editorial.nombre) ===")
for doc in libros.find({"editorial.nombre": "Secker & Warburg"}):
    print(doc.get("titulo"), doc.get("editorial"))

print("\n=== Regex (título que empieza con 'La') ===")
for doc in libros.find({"titulo": {"$regex": "^La", "$options": "i"}}):
    print(doc.get("titulo"))

# 3. Ordenamiento, skip, limit y count_documents
print("\n=== Top 5 más recientes (saltando 2) ===")
for doc in libros.find().sort("anio", -1).skip(2).limit(5):
    print(doc.get("titulo"), doc.get("anio"))

total_1900 = libros.count_documents({"anio": {"$gte": 1900}})
print("\nCantidad de libros desde 1900:", total_1900)