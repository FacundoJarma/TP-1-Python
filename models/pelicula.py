from datetime import datetime


class Pelicula:
    """Representa una película del catálogo del cine."""

    ANIOS_PARA_CLASICO = 20  # Umbral para considerar un estreno clásico

    GENEROS_VALIDOS = {
        "Acción", "Animación", "Ciencia Ficción", "Comedia",
        "Drama", "Horror", "Romance", "Suspenso", "Documental",
    }

    def __init__(
        self,
        id: int,
        titulo: str,
        genero: str = None,
        duracion_min: int = None,
        anio_estreno: int = None,
        id_director: int = None,
        director_nombre: str = None,   # campo enriquecido opcional (JOIN)
    ):
        self.id = id
        self.titulo = titulo
        self.genero = genero
        self.duracion_min = duracion_min
        self.anio_estreno = anio_estreno
        self.id_director = id_director
        self.director_nombre = director_nombre  

    def es_estreno_clasico(self) -> bool:
        """
        Retorna True si la película tiene más de ANIOS_PARA_CLASICO años
        desde su estreno. Una película sin año de estreno no es clásico.
        """
        if self.anio_estreno is None:
            return False
        anio_actual = datetime.now().year
        return (anio_actual - self.anio_estreno) > self.ANIOS_PARA_CLASICO

    def duracion_formateada(self) -> str:
        """
        Convierte la duración en minutos a formato legible 'Xh Ym'.
        Devuelve 'N/D' si la duración no está disponible.
        """
        if self.duracion_min is None:
            return "N/D"
        horas = self.duracion_min // 60
        minutos = self.duracion_min % 60
        if horas == 0:
            return f"{minutos}m"
        return f"{horas}h {minutos}m"

    def antiguedad(self) -> int | None:
        """Calcula los años transcurridos desde el estreno."""
        if self.anio_estreno is None:
            return None
        return datetime.now().year - self.anio_estreno

    def to_dict(self) -> dict:
        """Serializa el objeto a diccionario (útil para la interfaz)."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "duracion_min": self.duracion_min,
            "duracion_formateada": self.duracion_formateada(),
            "anio_estreno": self.anio_estreno,
            "id_director": self.id_director,
            "director_nombre": self.director_nombre,
            "es_estreno_clasico": self.es_estreno_clasico(),
            "antiguedad": self.antiguedad(),
        }
