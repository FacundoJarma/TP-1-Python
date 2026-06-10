from abc import ABC, abstractmethod
from typing import Any, Optional

from database import DatabaseConnection


class BaseRepository(ABC):

    def __init__(self, db: DatabaseConnection = None):
        self.db = db or DatabaseConnection()

    @property
    @abstractmethod
    def tabla(self) -> str:
        ...

    @abstractmethod
    def _fila_a_objeto(self, fila) -> Any:
        ...

    def obtener_todos(self) -> list:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {self.tabla}")
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_por_id(self, id: int) -> Optional[Any]:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {self.tabla} WHERE id = ?", (id,))
            fila = cursor.fetchone()
        return self._fila_a_objeto(fila) if fila else None

    def eliminar(self, id: int) -> bool:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"DELETE FROM {self.tabla} WHERE id = ?", (id,))
            conn.commit()
            return cursor.rowcount > 0

    def contar(self) -> int:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT COUNT(*) FROM {self.tabla}")
            return cursor.fetchone()[0]
