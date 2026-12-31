from pathlib import Path
import sys

notebook_dir = Path(__file__).resolve().parent
if str(notebook_dir) not in sys.path:
    sys.path.insert(0, str(notebook_dir))

from connect import db

libros = db["libros"]

# 1) Agrupar por autor y contar libros
print("=== 1) Libros por autor ===")
pipeline_autores = [
    {"$group": {"_id": "$autor", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}},
]
for doc in libros.aggregate(pipeline_autores):
    print(doc)

# 2) Unwind (desanidar arrays) y agrupar por categoría (y 'generos')
print("\n=== 2) Conteo por categoría/género ===")
pipeline_categorias = [
    {
        "$project": {
            "etiquetas": {
                "$setUnion": [
                    {"$ifNull": ["$generos", []]},
                    {"$ifNull": ["$categorias", []]},
                ]
            }
        }
    },
    {"$unwind": "$etiquetas"},
    {"$group": {"_id": "$etiquetas", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}},
]
for doc in libros.aggregate(pipeline_categorias):
    print(doc)

# 3) $lookup para join con colección 'editores'
print("\n=== 3) Join con editores ($lookup) ===")
pipeline_lookup = [
    {
        "$lookup": {
            "from": "editores",
            "localField": "editor_id",
            "foreignField": "_id",
            "as": "editor_info",
        }
    },
    {"$unwind": {"path": "$editor_info", "preserveNullAndEmptyArrays": True}},
    {"$project": {"titulo": 1, "editor_info.nombre": 1}},
]
for doc in libros.aggregate(pipeline_lookup):
    print(doc)