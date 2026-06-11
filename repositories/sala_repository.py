from database import DatabaseConnection
from models.sala import Sala
from repositories.base_repository import BaseRepository


class SalaRepository(BaseRepository):

    @property
    def tabla(self) -> str:
        return "salas"

    def _fila_a_objeto(self, fila) -> Sala:
        return Sala(id=fila["id"], nombre_sala=fila["nombre_sala"],
                    capacidad=fila["capacidad"], tipo_tecnologia=fila["tipo_tecnologia"])

    def agregar(self, sala: Sala) -> Sala:
        sql = "INSERT INTO salas (nombre_sala, capacidad, tipo_tecnologia) VALUES (?, ?, ?)"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (sala.nombre_sala, sala.capacidad, sala.tipo_tecnologia))
            conn.commit()
            sala.id = cursor.lastrowid
        return sala

    def actualizar(self, sala: Sala) -> bool:
        sql = "UPDATE salas SET nombre_sala=?, capacidad=?, tipo_tecnologia=? WHERE id=?"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (sala.nombre_sala, sala.capacidad, sala.tipo_tecnologia, sala.id))
            conn.commit()
            return cursor.rowcount > 0

    def obtener_gran_capacidad(self) -> list[Sala]:
        return [s for s in self.obtener_todos() if s.es_gran_capacidad()]

    def obtener_premium(self) -> list[Sala]:
        return [s for s in self.obtener_todos() if s.es_tecnologia_premium()]

    def capacidad_total(self) -> int:
        return sum(s.capacidad for s in self.obtener_todos() if s.capacidad is not None)

    def obtener_como_diccionarios(self) -> list[dict]:
        return [s.to_dict() for s in self.obtener_todos()]
