from database import DatabaseConnection


class BaseRepository:

    def __init__(self, db: DatabaseConnection):
        self.db = db

    @property
    def tabla(self) -> str:
        raise NotImplementedError

    def _fila_a_objeto(self, fila):
        raise NotImplementedError

    def obtener_todos(self) -> list:
        sql = f"SELECT * FROM {self.tabla}"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_por_id(self, id: int):
        sql = f"SELECT * FROM {self.tabla} WHERE id = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
        return self._fila_a_objeto(fila) if fila else None

    def eliminar(self, id: int) -> bool:
        sql = f"DELETE FROM {self.tabla} WHERE id = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (id,))
            conn.commit()
            return cursor.rowcount > 0
