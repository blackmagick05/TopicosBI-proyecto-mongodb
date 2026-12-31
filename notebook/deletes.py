from pathlib import Path
import sys

notebook_dir = Path(__file__).resolve().parent
if str(notebook_dir) not in sys.path:
    sys.path.insert(0, str(notebook_dir))

from connect import db

libros = db["libros"]

# 1. delete_one: eliminar un documento puntual
res = libros.delete_one({"titulo": "Algún título"})
print("delete_one -> eliminados:", res.deleted_count)

# 2. delete_many: eliminar documentos que cumplan una condición
res2 = libros.delete_many({"stock": {"$lte": 0}})
print("delete_many (stock <= 0) -> eliminados:", res2.deleted_count)

# 3. Vaciar colección (descomentar solo si quieres borrar todo)
# res3 = libros.delete_many({})
# print("Total eliminados:", res3.deleted_count)

print("Documentos restantes en libros:", libros.count_documents({}))