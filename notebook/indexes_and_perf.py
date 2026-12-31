from pathlib import Path
import sys

notebook_dir = Path(__file__).resolve().parent
if str(notebook_dir) not in sys.path:
    sys.path.insert(0, str(notebook_dir))

from connect import db

libros = db["libros"]

# 1. Índice simple
idx_titulo = libros.create_index("titulo")
print("Índice simple creado:", idx_titulo)

# 2. Índice compuesto
idx_autor_anio = libros.create_index([("autor", 1), ("anio", -1)])
print("Índice compuesto creado:", idx_autor_anio)

# 3. Índice en array (multikey)
idx_categorias = libros.create_index("categorias")
print("Índice multikey creado:", idx_categorias)

# 4. Índice único disperso (ignora documentos sin campo 'isbn')
idx_isbn = libros.create_index("isbn", unique=True, sparse=True)
print("Índice único disperso creado:", idx_isbn)

# 5. Ver índices actuales
print("\n=== Índices en colección libros ===")
for nombre, info in libros.index_information().items():
    print(nombre, "->", info.get("key"))

# 6. Revisar plan de ejecución con explain()
plan = db.command(
    "explain",
    {
        "find": "libros",
        "filter": {"autor": "Gabriel García Márquez"},
    },
    verbosity="executionStats",
)
exec_stats = plan.get("executionStats", {})
print("\n=== Explain (autor) ===")
print("nReturned:", exec_stats.get("nReturned"))
print("totalKeysExamined:", exec_stats.get("totalKeysExamined"))
print("totalDocsExamined:", exec_stats.get("totalDocsExamined"))
print("executionTimeMillis:", exec_stats.get("executionTimeMillis"))