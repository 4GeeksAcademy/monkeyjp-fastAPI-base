
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


# SQLite es una base de datos que funciona mediante un archivo.
# No necesitamos instalar ni configurar un servidor de base de datos.
engine = create_engine("sqlite:///./monsters.db")


# Una sesión nos permite realizar operaciones en la base de datos.
SessionLocal = sessionmaker(bind=engine)


# Clase base de la que heredarán nuestros modelos.
class Base(DeclarativeBase):
    pass


# Abre una sesión para cada solicitud y la cierra al finalizar.
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
