import streamlit as st
import pandas as pd
import sqlite3

from theme import section_header

DB = "gestion_cine.db"


def render():
    section_header(
        "📊",
        "Estadísticas del catálogo",
        "Análisis de la duración de las películas utilizando Pandas"
    )

    # Leer directamente desde la base con Pandas
    conexion = sqlite3.connect(DB)

    df = pd.read_sql("""
        SELECT titulo, genero, duracion_min, anio_estreno
        FROM peliculas
    """, conexion)

    conexion.close()

    if df.empty:
        st.info("No hay películas cargadas para analizar.")
        return

    # Cálculos con Pandas
    media = df["duracion_min"].mean()
    mediana = df["duracion_min"].median()
    moda = df["duracion_min"].mode().iloc[0]

    # Mostrar resultados
    col1, col2, col3 = st.columns(3)

    col1.metric("Media", f"{media:.1f} min")
    col2.metric("Mediana", f"{mediana:.0f} min")
    col3.metric("Moda", f"{moda} min")

    st.markdown("### Interpretación")

    diferencia = abs(media - mediana)

    if diferencia < 10:
        texto = (
            f"La **media ({media:.1f} min)** y la **mediana ({mediana:.0f} min)** "
            "son muy parecidas, lo que indica que las duraciones están bastante equilibradas "
            "y no existen valores extremos que alteren significativamente el promedio."
        )
    else:
        texto = (
            f"La **media ({media:.1f} min)** y la **mediana ({mediana:.0f} min)** "
            "presentan una diferencia considerable. Esto sugiere que algunas películas muy largas "
            "o muy cortas están desplazando el promedio."
        )

    texto += (
        f" Además, la **moda es {moda} minutos**, por lo que esa es la duración que más se repite "
        "dentro del catálogo."
    )

    st.write(texto)

    st.markdown("### Datos analizados")
    st.dataframe(df, use_container_width=True, hide_index=True)