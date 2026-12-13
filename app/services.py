
from sqlalchemy.orm import Session
from app.models import Monster


# SERVICIOS
# Contienen la lógica del negocio de nuestra aplicación.
#
# No necesitan conocer las URLs ni los métodos HTTP.
# Su trabajo es realizar operaciones con los datos.


# READ - Obtener todos los monstruos.
# min_level permite filtrar los resultados por nivel.

def get_all(db: Session, min_level: int = 1):
    return db.query(Monster).filter(
        Monster.level >= min_level
    ).all()


# READ - Obtener un monstruo por su ID.
# Si no existe, devuelve None.

def get_by_id(db: Session, monster_id: int):
    return db.get(Monster, monster_id)


# CREATE - Crear un monstruo.

def create(db: Session, data):

    # data es un objeto de Pydantic previamente validado.
    # model_dump() lo convierte en un diccionario.
    # ** distribuye el diccionario como argumentos del modelo.

    monster = Monster(**data.model_dump())

    # Añadimos el monstruo a la sesión.
    db.add(monster)

    # Guardamos los cambios en la base de datos.
    db.commit()

    # Recuperamos los datos actualizados, incluido el ID.
    db.refresh(monster)

    return monster


# UPDATE - Actualizar un monstruo.
# Podemos reutilizar este servicio tanto para PUT como para PATCH.

def update(db: Session, monster, data):

    # exclude_unset=True:
    # Solo obtiene los campos enviados por el cliente.
    #
    # exclude_none=True:
    # Ignora los valores nulos en este ejemplo.

    changes = data.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    # Recorremos los campos que queremos modificar.
    for key, value in changes.items():

        # setattr permite modificar un atributo dinámicamente.
        # Ejemplo: setattr(monster, "health", 50)
        # Es equivalente a: monster.health = 50

        setattr(monster, key, value)

    db.commit()
    db.refresh(monster)

    return monster


# DELETE - Eliminar un monstruo.

def delete(db: Session, monster):
    db.delete(monster)
    db.commit()
