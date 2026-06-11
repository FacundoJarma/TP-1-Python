from database import DatabaseConnection
from models.pelicula import Pelicula
from repositories.base_repository import BaseRepository


class PeliculaRepository(BaseRepository):

    @property
    def tabla(self) -> str:
        return "peliculas"

    def _fila_a_objeto(self, fila) -> Pelicula:
        director_nombre = None
        if "director_nombre" in fila.keys():
            director_nombre = fila["director_nombre"]
        return Pelicula(id=fila["id"], titulo=fila["titulo"], genero=fila["genero"],
                        duracion_min=fila["duracion_min"], anio_estreno=fila["anio_estreno"],
                        id_director=fila["id_director"], director_nombre=director_nombre)

    def agregar(self, pelicula: Pelicula) -> Pelicula:
        sql = "INSERT INTO peliculas (titulo, genero, duracion_min, anio_estreno, id_director) VALUES (?, ?, ?, ?, ?)"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (pelicula.titulo, pelicula.genero, pelicula.duracion_min,
                                 pelicula.anio_estreno, pelicula.id_director))
            conn.commit()
            pelicula.id = cursor.lastrowid
        return pelicula

    def actualizar(self, pelicula: Pelicula) -> bool:
        sql = "UPDATE peliculas SET titulo=?, genero=?, duracion_min=?, anio_estreno=?, id_director=? WHERE id=?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (pelicula.titulo, pelicula.genero, pelicula.duracion_min,
                                 pelicula.anio_estreno, pelicula.id_director, pelicula.id))
            conn.commit()
            return cursor.rowcount > 0

    def obtener_todas_con_director(self) -> list[Pelicula]:
        sql = """SELECT p.*, (d.nombre || ' ' || d.apellido) AS director_nombre
                 FROM peliculas p LEFT JOIN directores d ON p.id_director = d.id"""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            return [self._fila_a_objeto(f) for f in cursor.fetchall()]

    def obtener_clasicas(self) -> list[Pelicula]:
        return [p for p in self.obtener_todos() if p.es_estreno_clasico()]

    def agrupar_por_genero(self) -> dict[str, list[Pelicula]]:
        agrupadas: dict[str, list[Pelicula]] = {}
        for p in self.obtener_todos():
            agrupadas.setdefault(p.genero or "Sin género", []).append(p)
        return agrupadas

    def obtener_como_diccionarios(self) -> list[dict]:
        return [p.to_dict() for p in self.obtener_todas_con_director()]
