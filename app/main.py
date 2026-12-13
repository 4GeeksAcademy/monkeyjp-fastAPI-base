
from fastapi import FastAPI
from app.database import Base, engine
from app.routes import router


# FASTAPI
# Framework de Python que facilita la creación de APIs.
#
# Se encarga de recibir solicitudes HTTP, identificar
# endpoints, validar datos y generar respuestas.


# Crea las tablas de la base de datos si no existen.
Base.metadata.create_all(bind=engine)


# Creamos y configuramos nuestra aplicación.
app = FastAPI(
    title="Monster API",
    description="API to manage monsters in a video game",
    version="1.0.0"
)


# Registramos los endpoints definidos en routes.py.
app.include_router(router)


# Endpoint básico de bienvenida.
@app.get("/")
def home():
    return {"message": "Welcome to Monster API"}


# DOCUMENTACIÓN AUTOMÁTICA
#
# /docs
# Swagger UI: permite consultar y probar los endpoints.
#
# /redoc
# Documentación organizada para consultar la API.
#
# /openapi.json
# Especificación estructurada que describe toda la API.
# Puede ser interpretada por aplicaciones y agentes de IA.
#
# Una buena documentación debe explicar:
# - Qué hace cada endpoint.
# - Qué parámetros y datos necesita.
# - Qué respuestas devuelve.
# - Qué errores pueden producirse.
