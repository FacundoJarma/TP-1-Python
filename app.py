import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st

from setup_db import crear_base_cine
from database import DatabaseConnection
from repositories.director_repository import DirectorRepository
from repositories.pelicula_repository import PeliculaRepository
from repositories.sala_repository import SalaRepository
from secciones import peliculas, directores, salas, estadisticas
from theme import apply_theme

from secciones import peliculas, directores, salas


def get_repos():
    db = DatabaseConnection()
    return {
        "directores": DirectorRepository(db),
        "peliculas":  PeliculaRepository(db),
        "salas":      SalaRepository(db),
    }


def main():
    crear_base_cine()

    st.set_page_config(
        page_title="CineMaster Pro",
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    apply_theme()

    repos = get_repos()

    # ── Navegación ────────────────────────────────────────────────────────────
    seccion = st.sidebar.radio(
    "Sección",
    [
        "🎬  Películas",
        "🎥  Directores",
        "🏛️  Salas",
        "📊  Estadísticas"
    ],
    label_visibility="collapsed",
)

    st.sidebar.markdown("<div style='height:1px;background:#2a2a2a;margin:0.5rem 0;'></div>", unsafe_allow_html=True)
    st.sidebar.markdown(
        "<div style='font-size:0.68rem;color:#444;text-align:center;padding-top:0.5rem;'>ORT Cinema · Sistema de Gestión</div>",
        unsafe_allow_html=True
    )

    # ── Contenido ─────────────────────────────────────────────────────────────
    if "Películas" in seccion:
        peliculas.render(repos["peliculas"], repos["directores"])
    elif "Directores" in seccion:
        directores.render(repos["directores"])
    elif "Salas" in seccion:
        salas.render(repos["salas"])
    elif "Estadísticas" in seccion:
        estadisticas.render()

if __name__ == "__main__":
    main()
