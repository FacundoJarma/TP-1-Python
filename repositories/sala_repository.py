from typing import Optional

from database import DatabaseConnection
from models.sala import Sala
from repositories.base_repository import BaseRepository


class SalaRepository(BaseRepository):

    @property
    def tabla(self) -> str:
        return "salas"

    def _fila_a_objeto(self, fila) -> Sala:
        return Sala(
            id=fila["id"],
            nombre_sala=fila["nombre_sala"],
            capacidad=fila["capacidad"],
            tipo_tecnologia=fila["tipo_tecnologia"],
        )

    def agregar(self, sala: Sala) -> Sala:
        sql = """
            INSERT INTO salas (nombre_sala, capacidad, tipo_tecnologia)
            VALUES (?, ?, ?)
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (sala.nombre_sala, sala.capacidad, sala.tipo_tecnologia))
            conn.commit()
            sala.id = cursor.lastrowid
        return sala

    def actualizar(self, sala: Sala) -> bool:
        sql = """
            UPDATE salas
            SET nombre_sala = ?, capacidad = ?, tipo_tecnologia = ?
            WHERE id = ?
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (sala.nombre_sala, sala.capacidad, sala.tipo_tecnologia, sala.id))
            conn.commit()
            return cursor.rowcount > 0

    def obtener_por_tecnologia(self, tecnologia: str) -> list[Sala]:
        sql = "SELECT * FROM salas WHERE tipo_tecnologia = ?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (tecnologia,))
            filas = cursor.fetchall()
        return [self._fila_a_objeto(f) for f in filas]

    def obtener_gran_capacidad(self) -> list[Sala]:
        todas: list[Sala] = self.obtener_todos()
        return [s for s in todas if s.es_gran_capacidad()]

    def obtener_premium(self) -> list[Sala]:
        todas: list[Sala] = self.obtener_todos()
        return [s for s in todas if s.es_tecnologia_premium()]

    def agrupar_por_tecnologia(self) -> dict[str, list[Sala]]:
        todas: list[Sala] = self.obtener_todos()
        agrupadas: dict[str, list[Sala]] = {}
        for sala in todas:
            clave = sala.tipo_tecnologia or "Sin especificar"
            agrupadas.setdefault(clave, []).append(sala)
        return agrupadas

    def capacidad_total(self) -> int:
        todas: list[Sala] = self.obtener_todos()
        return sum(s.capacidad for s in todas if s.capacidad is not None)

    def obtener_como_diccionarios(self) -> list[dict]:
        return [s.to_dict() for s in self.obtener_todos()]
