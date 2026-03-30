# Sistema Académico API

Proyecto desarrollado con **FastAPI**, **SQLAlchemy** y **SQLite** para la gestión de estudiantes y profesores.

## Objetivo
Integrar una base de datos real al proyecto para reemplazar el almacenamiento en memoria RAM, permitiendo que los datos persistan aunque el servidor se reinicie.

## Tecnologías utilizadas
- Python 3
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Jinja2
- Uvicorn

## Funcionalidades
- CRUD de estudiantes
- CRUD de profesores
- Persistencia de datos con SQLite
- Estadísticas de estudiantes
- Vistas HTML con Jinja2
- Documentación automática con Swagger

## Estructura del proyecto
```bash
app/
├── main.py
├── config.py
├── database.py
├── models/
├── routers/
├── schemas/
├── services/
└── templates/

# Instalación y ejecución
1. Crear entorno virtual
python -m venv venv
2. Activar entorno virtual

En Windows PowerShell:

.\venv\Scripts\Activate.ps1
3. Instalar dependencias
pip install -r requirements.txt
4. Ejecutar el servidor
uvicorn app.main:app --reload
Rutas principales
Swagger: http://127.0.0.1:8000/docs
Estudiantes: http://127.0.0.1:8000/estudiantes/
Profesores: http://127.0.0.1:8000/profesores/
Vista HTML estudiantes: http://127.0.0.1:8000/ui
Vista HTML profesores: http://127.0.0.1:8000/ui/profesores
Notas
La base de datos local academico.db no se sube a GitHub.
El entorno virtual venv tampoco se incluye en el repositorio.
La documentación interactiva está disponible en Swagger.
Autor

Proyecto académico para práctica de integración de base de datos con SQLite + SQLAlchemy.