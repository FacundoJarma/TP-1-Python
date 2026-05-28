from typing import Optional

from database import DatabaseConnection
from models.pelicula import Pelicula
from repositories.base_repository import BaseRepository


class PeliculaRepository(BaseRepository):
    """
    Repositorio para la entidad Pelicula.
    Gestiona todas las operaciones de persistencia sobre la tabla 'peliculas'.
    """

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
        """
        Inserta una nueva película en la base de datos.
        Actualiza el id del objeto con el generado por SQLite y lo retorna.
        """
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
        """
        Actualiza los datos de una película existente.
        Retorna True si se modificó al menos una fila.
        """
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
        """
        Retorna todas las películas enriquecidas con el nombre completo
        del director mediante un LEFT JOIN.
        """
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
        """Retorna todas las películas de un director específico."""
        sql = "SELECT * FROM peliculas WHERE id_director = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (id_director,))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def buscar_por_titulo(self, titulo: str) -> list[Pelicula]:
        """Búsqueda parcial de películas por título (case-insensitive)."""
        sql = "SELECT * FROM peliculas WHERE titulo LIKE ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (f"%{titulo}%",))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_por_genero(self, genero: str) -> list[Pelicula]:
        """Retorna todas las películas de un género específico."""
        sql = "SELECT * FROM peliculas WHERE genero = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (genero,))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_clasicas(self) -> list[Pelicula]:
        """
        Recupera todas las películas y filtra en memoria las que son
        'Estreno Clásico' usando el método de dominio es_estreno_clasico().
        Ejemplo de procesamiento con lista de objetos de dominio.
        """
        todas: list[Pelicula] = self.obtener_todos()
        return [p for p in todas if p.es_estreno_clasico()]

    def agrupar_por_genero(self) -> dict[str, list[Pelicula]]:
        """
        Agrupa todas las películas en un diccionario indexado por género.
        Ejemplo de uso de diccionario para procesar objetos antes de mostrarlos.
        """
        todas: list[Pelicula] = self.obtener_todos()
        agrupadas: dict[str, list[Pelicula]] = {}
        for pelicula in todas:
            clave = pelicula.genero or "Sin género"
            agrupadas.setdefault(clave, []).append(pelicula)
        return agrupadas

    def obtener_como_diccionarios(self) -> list[dict]:
        """
        Retorna todas las películas (con director) como lista de diccionarios.
        Útil para renderizar en la interfaz sin exponer objetos de dominio.
        """
        return [p.to_dict() for p in self.obtener_todas_con_director()]
