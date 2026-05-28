from abc import ABC, abstractmethod
from typing import Any, Optional

from database import DatabaseConnection


class BaseRepository(ABC):
    """
    Repositorio base con operaciones CRUD genéricas.

    Todas las clases repositorio concretas heredan de aquí y sólo
    necesitan implementar los métodos abstractos de mapeo.
    """

    def __init__(self, db: DatabaseConnection = None):
        self.db = db or DatabaseConnection()

    @property
    @abstractmethod
    def tabla(self) -> str:
        """Nombre de la tabla en la base de datos."""

    @abstractmethod
    def _fila_a_objeto(self, fila) -> Any:
        """Convierte una fila de SQLite en el objeto de dominio correspondiente."""

    def obtener_todos(self) -> list:
        """Retorna todos los registros de la tabla como lista de objetos."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {self.tabla}")
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_por_id(self, id: int) -> Optional[Any]:
        """Retorna el objeto con el id dado, o None si no existe."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {self.tabla} WHERE id = ?", (id,))
            fila = cursor.fetchone()
        return self._fila_a_objeto(fila) if fila else None

    def eliminar(self, id: int) -> bool:
        """
        Elimina el registro con el id indicado.
        Retorna True si se eliminó al menos una fila.
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"DELETE FROM {self.tabla} WHERE id = ?", (id,))
            conn.commit()
            return cursor.rowcount > 0

    def contar(self) -> int:
        """Devuelve el total de registros en la tabla."""
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT COUNT(*) FROM {self.tabla}")
            return cursor.fetchone()[0]
