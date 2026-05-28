import sqlite3
import os
def crear_base_cine():
    db_existe = os.path.exists('gestion_cine.db')

    # Conexión (si no existe, se crea el archivo)
    conexion = sqlite3.connect('gestion_cine.db')
    cursor = conexion.cursor()

    # 1. Tabla de DIRECTORES
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS directores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            nacionalidad TEXT
        )
    ''')

    # 2. Tabla de PELÍCULAS (Relacionada con Directores)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS peliculas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            genero TEXT,
            duracion_min INTEGER,
            anio_estreno INTEGER,
            id_director INTEGER,
            FOREIGN KEY (id_director) REFERENCES directores (id)
        )
    ''')

    # 3. Tabla de SALAS
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS salas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_sala TEXT NOT NULL,
            capacidad INTEGER,
            tipo_tecnologia TEXT -- 2D, 3D, IMAX, 4DX
        )
    ''')

   
    if not db_existe:
        # Datos de ejemplo iniciales
        directores_iniciales = [
            ('Christopher', 'Nolan', 'Británico'),
            ('Greta', 'Gerwig', 'Estadounidense'),
            ('Damian', 'Szifron', 'Argentino')
        ]
        
        cursor.executemany('INSERT INTO directores (nombre, apellido, nacionalidad) VALUES (?, ?, ?)', directores_iniciales)

        # Película de ejemplo vinculada al primer director (Nolan)
        cursor.execute('INSERT INTO peliculas (titulo, genero, duracion_min, anio_estreno, id_director) VALUES (?, ?, ?, ?, ?)', 
                    ('Inception', 'Ciencia Ficción', 148, 2010, 1))

        print("Datos iniciales cargados.")

    conexion.commit()
    conexion.close()
    print("Base de datos lista.")

if __name__ == "__main__":
    crear_base_cine()