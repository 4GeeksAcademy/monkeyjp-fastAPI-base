
from pydantic import BaseModel, Field


# PYDANTIC
# Librería de Python que permite definir, validar y transformar datos.
#
# Un schema define qué información esperamos recibir o devolver.
#
# A diferencia del modelo de SQLAlchemy, el schema no define
# cómo se guardan los datos, sino cómo se intercambian.


# SCHEMA DE ENTRADA
# Define los datos necesarios para crear un monstruo.

class MonsterCreate(BaseModel):

    # Campo obligatorio de tipo string.
    # Debe tener al menos un carácter.
    name: str = Field(min_length=1)

    # Campo obligatorio de tipo entero.
    # ge = mayor o igual que.
    health: int = Field(ge=0)

    # Campo con valor por defecto.
    # Si no se envía, su valor será 1.
    # le = menor o igual que.
    level: int = Field(default=1, ge=1, le=100)


# SCHEMA DE RESPUESTA
# Define qué información devolverá nuestra API.
#
# Recibimos name, health y level, pero devolvemos también el ID.
# No siempre queremos devolver los mismos datos que recibimos.

class MonsterResponse(BaseModel):
    id: int
    name: str
    health: int
    level: int


# SCHEMA PARA PUT
# Todos los campos son obligatorios porque PUT reemplaza
# completamente los datos editables del recurso.

class MonsterReplace(BaseModel):
    name: str = Field(min_length=1)
    health: int = Field(ge=0)
    level: int = Field(ge=1, le=100)


# SCHEMA PARA PATCH
# Permite enviar únicamente los campos que queremos modificar.
# Todos los campos pueden omitirse.

class MonsterUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    health: int | None = Field(default=None, ge=0)
    level: int | None = Field(default=None, ge=1, le=100)


# VALIDACIÓN Y CONVERSIÓN
#
# Pydantic comprueba automáticamente los tipos y las reglas.
#
# MonsterCreate(name="Dragon", health=100)      -> Correcto
# MonsterCreate(name="Dragon", health="100")    -> Convierte a int
# MonsterCreate(name="Dragon", health="hola")   -> Error
# MonsterCreate(name="Dragon", health=-100)     -> Error
# MonsterCreate(name="Dragon")                 -> Falta health
#
# Si la validación falla en una solicitud HTTP,
# FastAPI devuelve automáticamente un error 422.


# SERIALIZACIÓN Y DESERIALIZACIÓN
#
# Deserialización: transformar JSON en datos de Python.
# Serialización: transformar datos de Python en JSON.
#
# monster = MonsterCreate(name="Dragon", health=100)
#
# monster.model_dump()       -> Diccionario de Python
# monster.model_dump_json()  -> Texto en formato JSON
#
# FastAPI realiza automáticamente la conversión de las
# solicitudes y respuestas cuando utilizamos schemas.
