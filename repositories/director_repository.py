from typing import Optional

from database import DatabaseConnection
from models.director import Director
from repositories.base_repository import BaseRepository


class DirectorRepository(BaseRepository):
    """
    Repositorio para la entidad Director.
    Gestiona todas las operaciones de persistencia sobre la tabla 'directores'.
    """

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
        """
        Inserta un nuevo director en la base de datos.
        Actualiza el id del objeto con el generado por SQLite y lo retorna.
        """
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
        """
        Actualiza los datos de un director existente.
        Retorna True si se modificó al menos una fila.
        """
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
        """Busca directores cuyo apellido contenga el texto indicado (case-insensitive)."""
        sql = "SELECT * FROM directores WHERE apellido LIKE ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (f"%{apellido}%",))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def buscar_por_nacionalidad(self, nacionalidad: str) -> list[Director]:
        """Retorna todos los directores de una nacionalidad específica."""
        sql = "SELECT * FROM directores WHERE nacionalidad = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nacionalidad,))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_latinoamericanos(self) -> list[Director]:
        """
        Recupera todos los directores y filtra en memoria los latinoamericanos
        usando el método de dominio es_latinoamericano().
        Ejemplo de uso de lista con objetos de dominio.
        """
        todos: list[Director] = self.obtener_todos()
        return [d for d in todos if d.es_latinoamericano()]

    def obtener_como_diccionarios(self) -> list[dict]:
        """
        Retorna todos los directores como lista de diccionarios.
        Útil para renderizar en la interfaz sin exponer objetos de dominio.
        """
        return [d.to_dict() for d in self.obtener_todos()]
