
from sqlalchemy import Column, Integer, String
from app.database import Base


# MODELO
# Representa cómo se almacena una entidad en la base de datos.
#
# SQLAlchemy es un ORM: permite trabajar con bases de datos
# utilizando clases y objetos de Python en lugar de escribir SQL.


class Monster(Base):

    # Nombre de la tabla en la base de datos.
    __tablename__ = "monsters"

    # Identificador único generado por la base de datos.
    id = Column(Integer, primary_key=True)

    # Columnas de nuestra tabla.
    # nullable=False significa que no permiten valores nulos.
    name = Column(String, nullable=False)
    health = Column(Integer, nullable=False)
    level = Column(Integer, nullable=False)
