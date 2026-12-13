
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app import services
from app.schemas import (
    MonsterCreate,
    MonsterResponse,
    MonsterReplace,
    MonsterUpdate
)


# API
# Permite que diferentes aplicaciones intercambien información.
#
# ENDPOINT
# Es un punto de acceso compuesto por un método HTTP y una ruta.
#
# REST
# Es un estilo de arquitectura para diseñar APIs.
# Una de sus convenciones es utilizar nombres de recursos
# en las URLs y métodos HTTP para indicar las acciones.
#
# Incorrecto: GET /getMonsters
# Correcto:   GET /monsters
#
# CRUD: Create, Read, Update, Delete.
#
# POST   -> Crear
# GET    -> Leer
# PUT    -> Reemplazar
# PATCH  -> Modificar parcialmente
# DELETE -> Eliminar


# APIRouter permite organizar los endpoints en archivos separados.
#
# prefix: ruta común para todos estos endpoints.
# tags: agrupa los endpoints en la documentación de Swagger.

router = APIRouter(
    prefix="/monsters",
    tags=["Monsters"]
)


# Depends(get_db):
# FastAPI nos proporciona automáticamente una sesión
# de base de datos para cada solicitud.


# Función auxiliar para buscar un monstruo.
# Evita repetir la misma validación en varios endpoints.

def find_monster(db: Session, monster_id: int):
    monster = services.get_by_id(db, monster_id)

    if monster is None:

        # HTTPException permite devolver errores HTTP.
        # 404: el recurso solicitado no existe.

        raise HTTPException(
            status_code=404,
            detail="Monster not found"
        )

    return monster


# ---------------------------------------------------
# GET - Obtener todos los monstruos
# ---------------------------------------------------
#
# GET solo consulta información, no modifica datos.
#
# QUERY PARAMETERS
# Permiten enviar filtros u opciones mediante la URL.
#
# GET /monsters
# GET /monsters?min_level=5
#
# response_model controla la estructura de la respuesta.
# list[MonsterResponse] indica que devolvemos una lista.


@router.get(
    "",
    response_model=list[MonsterResponse],
    summary="Get all monsters",
    description="Returns monsters filtered by minimum level"
)
def get_monsters(
    min_level: int = Query(default=1, ge=1, le=100),
    db: Session = Depends(get_db)
):
    # 200 OK: solicitud exitosa (valor por defecto).
    return services.get_all(db, min_level)


# ---------------------------------------------------
# GET - Obtener un monstruo por ID
# ---------------------------------------------------
#
# PATH PARAMETERS
# Son valores que forman parte de la ruta.
# Permiten identificar un recurso específico.
#
# GET /monsters/1
#
# FastAPI captura el ID y lo convierte en un entero.


@router.get(
    "/{monster_id}",
    response_model=MonsterResponse,
    summary="Get a monster by ID",
    responses={
        404: {"description": "Monster not found"}
    }
)
def get_monster(
    monster_id: int,
    db: Session = Depends(get_db)
):
    return find_monster(db, monster_id)


# ---------------------------------------------------
# POST - Crear un monstruo
# ---------------------------------------------------
#
# BODY
# Contiene los datos que enviamos al backend.
#
# Normalmente enviamos información en formato JSON.
#
# HEADERS
# Contienen información adicional sobre la solicitud.
#
# Ejemplo: Content-Type: application/json
# Indica que el contenido enviado está en formato JSON.
#
# FastAPI utiliza MonsterCreate para validar el body
# antes de ejecutar la función.
#
# Si los datos son incorrectos, devuelve 422 automáticamente.


@router.post(
    "",
    response_model=MonsterResponse,
    status_code=201,
    summary="Create a monster",
    description="Creates a new monster in the game"
)
def create_monster(
    data: MonsterCreate,
    db: Session = Depends(get_db)
):
    # 201 Created: recurso creado correctamente.
    return services.create(db, data)


# ---------------------------------------------------
# PUT - Reemplazar un monstruo
# ---------------------------------------------------
#
# PUT requiere todos los campos editables del recurso.
#
# Ejemplo:
# {
#     "name": "Dragon",
#     "health": 100,
#     "level": 10
# }


@router.put(
    "/{monster_id}",
    response_model=MonsterResponse,
    summary="Replace a monster"
)
def replace_monster(
    monster_id: int,
    data: MonsterReplace,
    db: Session = Depends(get_db)
):
    monster = find_monster(db, monster_id)

    return services.update(db, monster, data)


# ---------------------------------------------------
# PATCH - Actualizar parcialmente un monstruo
# ---------------------------------------------------
#
# PATCH permite modificar únicamente algunos campos.
#
# Por ejemplo, después de una batalla podemos cambiar
# solamente los puntos de vida:
#
# {
#     "health": 50
# }
#
# El resto de los datos permanece igual.


@router.patch(
    "/{monster_id}",
    response_model=MonsterResponse,
    summary="Update a monster"
)
def update_monster(
    monster_id: int,
    data: MonsterUpdate,
    db: Session = Depends(get_db)
):
    monster = find_monster(db, monster_id)

    return services.update(db, monster, data)


# ---------------------------------------------------
# DELETE - Eliminar un monstruo
# ---------------------------------------------------
#
# DELETE elimina un recurso existente.
#
# 204 No Content:
# La operación fue exitosa y no devuelve contenido.


@router.delete(
    "/{monster_id}",
    status_code=204,
    summary="Delete a monster"
)
def delete_monster(
    monster_id: int,
    db: Session = Depends(get_db)
):
    monster = find_monster(db, monster_id)

    services.delete(db, monster)


# DOCUMENTACIÓN
#
# FastAPI genera automáticamente la documentación.
#
# tags: agrupa endpoints por categorías.
# summary: título corto del endpoint.
# description: explicación de su funcionamiento.
# response_model: estructura de la respuesta.
# responses: documenta posibles respuestas adicionales.
# status_code: código HTTP de éxito.
#
# responses documenta los errores, pero no los genera.
# Para generar un error podemos utilizar HTTPException.
