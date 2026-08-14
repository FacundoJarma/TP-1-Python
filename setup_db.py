import os
import pandas as pd

from database import DatabaseConnection

DB = "gestion_cine.db"


def alta_director(cursor, nombre, apellido, nacionalidad):
    cursor.execute("""
        INSERT INTO directores (nombre, apellido, nacionalidad)
        VALUES (?, ?, ?)
    """, (nombre, apellido, nacionalidad))


def alta_pelicula(cursor, titulo, genero, duracion, anio, id_director):
    cursor.execute("""
        INSERT INTO peliculas (titulo, genero, duracion_min, anio_estreno, id_director)
        VALUES (?, ?, ?, ?, ?)
    """, (titulo, genero, duracion, anio, id_director))


def alta_sala(cursor, nombre_sala, capacidad, tecnologia):
    cursor.execute("""
        INSERT INTO salas (nombre_sala, capacidad, tipo_tecnologia)
        VALUES (?, ?, ?)
    """, (nombre_sala, capacidad, tecnologia))


def cargar_csv(cursor):
    # Directores
    df = pd.read_csv("data/directores.csv")
    for _, fila in df.iterrows():
        alta_director(cursor,
                      fila["nombre"],
                      fila["apellido"],
                      fila["nacionalidad"])

    # Películas
    df = pd.read_csv("data/peliculas.csv")
    for _, fila in df.iterrows():
        alta_pelicula(cursor,
                      fila["titulo"],
                      fila["genero"],
                      int(fila["duracion_min"]),
                      int(fila["anio_estreno"]),
                      int(fila["id_director"]))

    # Salas
    df = pd.read_csv("data/salas.csv")
    for _, fila in df.iterrows():
        alta_sala(cursor,
                  fila["nombre_sala"],
                  int(fila["capacidad"]),
                  fila["tipo_tecnologia"])

    print("CSV cargados correctamente.")


def crear_base_cine():
    db_existe = os.path.exists(DB)

    db = DatabaseConnection(DB)
    conexion = db.get_connection()
    cursor = conexion.cursor()

    # Crear tablas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS directores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            nacionalidad TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS peliculas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            genero TEXT,
            duracion_min INTEGER,
            anio_estreno INTEGER,
            id_director INTEGER,
            FOREIGN KEY (id_director) REFERENCES directores(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS salas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_sala TEXT NOT NULL,
            capacidad INTEGER,
            tipo_tecnologia TEXT
        )
    """)

    # Cargar datos iniciales solo una vez
    if not db_existe:
        cargar_csv(cursor)
        print("Datos iniciales cargados desde CSV.")

    conexion.commit()
    conexion.close()
    print("Base de datos lista.")


if __name__ == "__main__":
    crear_base_cine()