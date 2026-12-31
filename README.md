# 📚 TopicosBI-proyecto-mongodb-A – Gestión de Datos Bibliográficos con Python, MongoDB y Jenkins

## 📖 Descripción General
Este proyecto tiene como objetivo aplicar conceptos de bases de datos NoSQL, análisis de datos y automatización CI/CD integrando **Python**, **PyMongo**, **Pandas**, **JupyterLab**, **MongoDB** y **Jenkins**. Simula la gestión de una biblioteca (`biblioteca27`) sobre las colecciones `libros` y `editores`, cubriendo desde la carga de datos y operaciones CRUD hasta consultas avanzadas, indexación, agregaciones, visualización y validación automatizada.

## 🧭 Fases del Proyecto
- 🔧 1. Preparación del entorno y conexión
- 📥 2. Carga y operaciones CRUD
- 🔎 3. Consultas avanzadas, índices y agregaciones
- 📊 4. Tutorial interactivo y visualización con Pandas
- ⚙️ 5. Integración continua con Jenkins

## 🎯 Competencias a Desarrollar
- Dominio práctico de bases de datos NoSQL con MongoDB y `biblioteca27`.
- Conexión y manipulación de colecciones desde Python con `pymongo` (`v4.20.3`).
- Análisis y visualización tabular/gráfica con `pandas` y Jupyter notebooks.
- Optimización de consultas mediante índices y análisis con `explain()`.
- Pipelines de agregación (`$group`, `$unwind`, `$lookup`).
- Control de versiones con Git/GitHub y ejecución automatizada mediante `Jenkinsfile`.

## 📁 Estructura del Proyecto
```text
TopicosBI-proyecto-mongodb-A/
├── data/
│   └── sample_data.json
├── notebook/
│   ├── connect.py
│   ├── inserts.ipynb
│   ├── reads.py
│   ├── updates.py
│   ├── deletes.py
│   ├── advanced_queries.py
│   ├── indexes_and_perf.py
│   ├── aggregation_examples.py
│   └── tutorial_mongodb.ipynb
├── .env.example
├── .gitignore
├── Jenkinsfile
├── requirements.txt
└── README.md