from datetime import datetime


class Director:

    NACIONALIDADES_LATAM = {
        "Argentino", "Mexicano", "Brasileño", "Colombiano",
        "Chileno", "Peruano", "Uruguayo", "Venezolano",
    }

    def __init__(
        self,
        id: int,
        nombre: str,
        apellido: str,
        nacionalidad: str = None,
    ):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.nacionalidad = nacionalidad


    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellido}"

    def es_latinoamericano(self) -> bool:
        if self.nacionalidad is None:
            return False
        return self.nacionalidad in self.NACIONALIDADES_LATAM

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "nombre_completo": self.nombre_completo(),
            "nacionalidad": self.nacionalidad,
            "es_latinoamericano": self.es_latinoamericano(),
        }
