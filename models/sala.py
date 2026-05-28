class Sala:
    """Representa una sala de proyección del cine."""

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
        """
        Retorna True si la sala tiene al menos UMBRAL_GRAN_CAPACIDAD butacas.
        Una sala sin capacidad registrada no se considera de gran capacidad.
        """
        if self.capacidad is None:
            return False
        return self.capacidad >= self.UMBRAL_GRAN_CAPACIDAD

    def es_tecnologia_premium(self) -> bool:
        """
        Determina si la sala usa tecnología premium (IMAX o 4DX).
        """
        if self.tipo_tecnologia is None:
            return False
        return self.tipo_tecnologia.upper() in self.TECNOLOGIAS_PREMIUM

    def categoria(self) -> str:
        """
        Devuelve una etiqueta combinada de capacidad y tecnología.
        Ejemplos: 'Gran Capacidad · IMAX', 'Estándar · 2D'
        """
        cap = "Gran Capacidad" if self.es_gran_capacidad() else "Estándar"
        tec = self.tipo_tecnologia if self.tipo_tecnologia else "Sin especificar"
        return f"{cap} · {tec}"

    def to_dict(self) -> dict:
        """Serializa el objeto a diccionario (útil para la interfaz)."""
        return {
            "id": self.id,
            "nombre_sala": self.nombre_sala,
            "capacidad": self.capacidad,
            "tipo_tecnologia": self.tipo_tecnologia,
            "es_gran_capacidad": self.es_gran_capacidad(),
            "es_tecnologia_premium": self.es_tecnologia_premium(),
            "categoria": self.categoria(),
        }
