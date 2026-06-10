from typing import Optional

from database import DatabaseConnection
from models.pelicula import Pelicula
from repositories.base_repository import BaseRepository


class PeliculaRepository(BaseRepository):

    @property
    def tabla(self) -> str:
        return "peliculas"


    def _fila_a_objeto(self, fila) -> Pelicula:
        # Soporta filas simples (SELECT * FROM peliculas) y
        # filas enriquecidas con JOIN de directores.
        director_nombre = None
        if "director_nombre" in fila.keys():
            director_nombre = fila["director_nombre"]

        return Pelicula(
            id=fila["id"],
            titulo=fila["titulo"],
            genero=fila["genero"],
            duracion_min=fila["duracion_min"],
            anio_estreno=fila["anio_estreno"],
            id_director=fila["id_director"],
            director_nombre=director_nombre,
        )

    def agregar(self, pelicula: Pelicula) -> Pelicula:
        sql = """
            INSERT INTO peliculas (titulo, genero, duracion_min, anio_estreno, id_director)
            VALUES (?, ?, ?, ?, ?)
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (
                pelicula.titulo,
                pelicula.genero,
                pelicula.duracion_min,
                pelicula.anio_estreno,
                pelicula.id_director,
            ))
            conn.commit()
            pelicula.id = cursor.lastrowid
        return pelicula

    def actualizar(self, pelicula: Pelicula) -> bool:
        sql = """
            UPDATE peliculas
            SET titulo = ?, genero = ?, duracion_min = ?, anio_estreno = ?, id_director = ?
            WHERE id = ?
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (
                pelicula.titulo,
                pelicula.genero,
                pelicula.duracion_min,
                pelicula.anio_estreno,
                pelicula.id_director,
                pelicula.id,
            ))
            conn.commit()
            return cursor.rowcount > 0

    def obtener_todas_con_director(self) -> list[Pelicula]:
        sql = """
            SELECT
                p.*,
                (d.nombre || ' ' || d.apellido) AS director_nombre
            FROM peliculas p
            LEFT JOIN directores d ON p.id_director = d.id
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_por_director(self, id_director: int) -> list[Pelicula]:
        sql = "SELECT * FROM peliculas WHERE id_director = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (id_director,))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def buscar_por_titulo(self, titulo: str) -> list[Pelicula]:
        sql = "SELECT * FROM peliculas WHERE titulo LIKE ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (f"%{titulo}%",))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_por_genero(self, genero: str) -> list[Pelicula]:
        sql = "SELECT * FROM peliculas WHERE genero = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (genero,))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_clasicas(self) -> list[Pelicula]:
        todas: list[Pelicula] = self.obtener_todos()
        return [p for p in todas if p.es_estreno_clasico()]

    def agrupar_por_genero(self) -> dict[str, list[Pelicula]]:
        todas: list[Pelicula] = self.obtener_todos()
        agrupadas: dict[str, list[Pelicula]] = {}
        for pelicula in todas:
            clave = pelicula.genero or "Sin género"
            agrupadas.setdefault(clave, []).append(pelicula)
        return agrupadas

    def obtener_como_diccionarios(self) -> list[dict]:
        return [p.to_dict() for p in self.obtener_todas_con_director()]
