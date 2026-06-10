from typing import Optional

from database import DatabaseConnection
from models.director import Director
from repositories.base_repository import BaseRepository


class DirectorRepository(BaseRepository):

    @property
    def tabla(self) -> str:
        return "directores"

    def _fila_a_objeto(self, fila) -> Director:
        return Director(
            id=fila["id"],
            nombre=fila["nombre"],
            apellido=fila["apellido"],
            nacionalidad=fila["nacionalidad"],
        )

    def agregar(self, director: Director) -> Director:
        sql = """
            INSERT INTO directores (nombre, apellido, nacionalidad)
            VALUES (?, ?, ?)
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (director.nombre, director.apellido, director.nacionalidad))
            conn.commit()
            director.id = cursor.lastrowid
        return director

    def actualizar(self, director: Director) -> bool:
        sql = """
            UPDATE directores
            SET nombre = ?, apellido = ?, nacionalidad = ?
            WHERE id = ?
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (director.nombre, director.apellido, director.nacionalidad, director.id))
            conn.commit()
            return cursor.rowcount > 0

    def buscar_por_apellido(self, apellido: str) -> list[Director]:
        sql = "SELECT * FROM directores WHERE apellido LIKE ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (f"%{apellido}%",))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def buscar_por_nacionalidad(self, nacionalidad: str) -> list[Director]:
        sql = "SELECT * FROM directores WHERE nacionalidad = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nacionalidad,))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_latinoamericanos(self) -> list[Director]:
        todos: list[Director] = self.obtener_todos()
        return [d for d in todos if d.es_latinoamericano()]

    def obtener_como_diccionarios(self) -> list[dict]:
        return [d.to_dict() for d in self.obtener_todos()]
