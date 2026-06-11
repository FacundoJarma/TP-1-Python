from datetime import datetime


class Pelicula:

    ANIOS_PARA_CLASICO = 20

    GENEROS_VALIDOS = {
        "Acción", "Animación", "Ciencia Ficción", "Comedia",
        "Drama", "Horror", "Romance", "Suspenso", "Documental",
    }

    def __init__(self, id, titulo, genero=None, duracion_min=None,
                 anio_estreno=None, id_director=None, director_nombre=None):
        self.id = id
        self.titulo = titulo
        self.genero = genero
        self.duracion_min = duracion_min
        self.anio_estreno = anio_estreno
        self.id_director = id_director
        self.director_nombre = director_nombre

    def es_estreno_clasico(self) -> bool:
        if self.anio_estreno is None:
            return False
        return (datetime.now().year - self.anio_estreno) > self.ANIOS_PARA_CLASICO

    def duracion_formateada(self) -> str:
        if self.duracion_min is None:
            return "N/D"
        horas = self.duracion_min // 60
        minutos = self.duracion_min % 60
        return f"{horas}h {minutos}m" if horas else f"{minutos}m"

    def antiguedad(self):
        if self.anio_estreno is None:
            return None
        return datetime.now().year - self.anio_estreno

    def to_dict(self) -> dict:
        return {
            "id": self.id, "titulo": self.titulo, "genero": self.genero,
            "duracion_min": self.duracion_min,
            "duracion_formateada": self.duracion_formateada(),
            "anio_estreno": self.anio_estreno, "id_director": self.id_director,
            "director_nombre": self.director_nombre,
            "es_estreno_clasico": self.es_estreno_clasico(),
            "antiguedad": self.antiguedad(),
        }
from datetime import datetime


class Pelicula:

    ANIOS_PARA_CLASICO = 20

    GENEROS_VALIDOS = {
        "Acción", "Animación", "Ciencia Ficción", "Comedia",
        "Drama", "Horror", "Romance", "Suspenso", "Documental",
    }

    def __init__(self, id, titulo, genero=None, duracion_min=None,
                 anio_estreno=None, id_director=None, director_nombre=None):
        self.id = id
        self.titulo = titulo
        self.genero = genero
        self.duracion_min = duracion_min
        self.anio_estreno = anio_estreno
        self.id_director = id_director
        self.director_nombre = director_nombre

    def es_estreno_clasico(self) -> bool:
        if self.anio_estreno is None:
            return False
        return (datetime.now().year - self.anio_estreno) > self.ANIOS_PARA_CLASICO

    def duracion_formateada(self) -> str:
        if self.duracion_min is None:
            return "N/D"
        horas = self.duracion_min // 60
        minutos = self.duracion_min % 60
        return f"{horas}h {minutos}m" if horas else f"{minutos}m"

    def antiguedad(self):
        if self.anio_estreno is None:
            return None
        return datetime.now().year - self.anio_estreno

    def to_dict(self) -> dict:
        return {
            "id": self.id, "titulo": self.titulo, "genero": self.genero,
            "duracion_min": self.duracion_min,
            "duracion_formateada": self.duracion_formateada(),
            "anio_estreno": self.anio_estreno, "id_director": self.id_director,
            "director_nombre": self.director_nombre,
            "es_estreno_clasico": self.es_estreno_clasico(),
            "antiguedad": self.antiguedad(),
        }
