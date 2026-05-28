import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st

from database import DatabaseConnection
from repositories.director_repository import DirectorRepository
from repositories.pelicula_repository import PeliculaRepository
from repositories.sala_repository import SalaRepository


from pages import peliculas, directores, salas


def get_repos():
    db = DatabaseConnection()
    return {
        "directores": DirectorRepository(db),
        "peliculas":  PeliculaRepository(db),
        "salas":      SalaRepository(db),
    }


def main():
    st.set_page_config(page_title="Gestión de Cine", layout="wide")
    st.title("Sistema de Gestión de Cine")

    repos = get_repos()

    seccion = st.sidebar.radio(
        "Navegación",
        ["Películas", "Directores", "Salas"],
    )

    if seccion == "Películas":
        peliculas.render(repos["peliculas"], repos["directores"])
    elif seccion == "Directores":
        directores.render(repos["directores"])
    elif seccion == "Salas":
        salas.render(repos["salas"])


if __name__ == "__main__":
    main()
