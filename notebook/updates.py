from pathlib import Path
import sys
from pymongo import UpdateOne

notebook_dir = Path(__file__).resolve().parent
if str(notebook_dir) not in sys.path:
    sys.path.insert(0, str(notebook_dir))

from connect import db

libros = db["libros"]

# 1. update_one: aumentar stock en 1 para un título
res = libros.update_one({"titulo": "Don Quijote"}, {"$inc": {"stock": 1}})
print("update_one -> matched:", res.matched_count, "modified:", res.modified_count)

# 2. update_many: agregar campo 'disponible' a todos los documentos
res2 = libros.update_many({}, {"$set": {"disponible": True}})
print("update_many -> matched:", res2.matched_count, "modified:", res2.modified_count)

# 3. replace_one: reemplazar documento completo (cuidado con _id)
nuevo = {
    "titulo": "Don Quijote — edición nueva",
    "autor": "Cervantes",
    "anio": 1605,
    "stock": 3,
    "disponible": True,
}
res3 = libros.replace_one({"titulo": "Don Quijote"}, nuevo)
print("replace_one -> matched:", res3.matched_count, "modified:", res3.modified_count)

# 4. bulk_write: varios updates en lote
operations = [
    UpdateOne({"titulo": "1984"}, {"$set": {"stock": 5}}),
]
res_bulk = libros.bulk_write(operations)
print("bulk_write -> modified:", res_bulk.modified_count)