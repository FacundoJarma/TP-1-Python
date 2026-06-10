class Sala:

    UMBRAL_GRAN_CAPACIDAD = 150 
    TECNOLOGIAS_PREMIUM = {"IMAX", "4DX"}

    def __init__(
        self,
        id: int,
        nombre_sala: str,
        capacidad: int = None,
        tipo_tecnologia: str = None,
    ):
        self.id = id
        self.nombre_sala = nombre_sala
        self.capacidad = capacidad
        self.tipo_tecnologia = tipo_tecnologia

  
    def es_gran_capacidad(self) -> bool:
        if self.capacidad is None:
            return False
        return self.capacidad >= self.UMBRAL_GRAN_CAPACIDAD

    def es_tecnologia_premium(self) -> bool:
        if self.tipo_tecnologia is None:
            return False
        return self.tipo_tecnologia.upper() in self.TECNOLOGIAS_PREMIUM

    def categoria(self) -> str:
        cap = "Gran Capacidad" if self.es_gran_capacidad() else "Estándar"
        tec = self.tipo_tecnologia if self.tipo_tecnologia else "Sin especificar"
        return f"{cap} · {tec}"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre_sala": self.nombre_sala,
            "capacidad": self.capacidad,
            "tipo_tecnologia": self.tipo_tecnologia,
            "es_gran_capacidad": self.es_gran_capacidad(),
            "es_tecnologia_premium": self.es_tecnologia_premium(),
            "categoria": self.categoria(),
        }
