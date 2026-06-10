import streamlit as st
from datetime import datetime

from models.pelicula import Pelicula
from repositories.pelicula_repository import PeliculaRepository
from repositories.director_repository import DirectorRepository


# ── Helpers de validación ────────────────────────────────────────────────────

def validar_pelicula(titulo: str, duracion: int, anio: int) -> list[str]:
    errores = []
    if not titulo.strip():
        errores.append("El título no puede estar vacío.")
    if duracion <= 0:
        errores.append("La duración debe ser mayor a 0 minutos.")
    anio_actual = datetime.now().year
    if anio < 1888 or anio > anio_actual + 2:
        errores.append(f"El año de estreno debe estar entre 1888 y {anio_actual + 2}.")
    return errores


# ── Funciones de presentación ────────────────────────────────────────────────

def construir_tabla(peliculas: list[Pelicula]) -> list[dict]:
    filas = []
    for p in peliculas:
        filas.append({
            "ID":        p.id,
            "Título":    p.titulo,
            "Género":    p.genero or "—",
            "Duración":  p.duracion_formateada(),
            "Año":       p.anio_estreno or "—",
            "Director":  p.director_nombre or "—",
            "Clásico":   "⭐ Sí" if p.es_estreno_clasico() else "No",
        })
    return filas


def seccion_listado(repo_pel: PeliculaRepository):
    st.subheader("Listado de películas")

    todas = repo_pel.obtener_todas_con_director()

    # Filtros
    col1, col2 = st.columns(2)
    with col1:
        generos_disponibles = sorted({p.genero for p in todas if p.genero})
        genero_sel = st.selectbox("Filtrar por género", ["Todos"] + generos_disponibles)
    with col2:
        solo_clasicas = st.checkbox("Solo estrenos clásicos (>20 años)")

    # Aplicar filtros usando bucle
    resultado = []
    for p in todas:
        if genero_sel != "Todos" and p.genero != genero_sel:
            continue
        if solo_clasicas and not p.es_estreno_clasico():
            continue
        resultado.append(p)

    if resultado:
        st.dataframe(construir_tabla(resultado), use_container_width=True)
        st.caption(f"{len(resultado)} película(s) encontrada(s).")
    else:
        st.info("No hay películas que coincidan con los filtros.")


def seccion_alta(repo_pel: PeliculaRepository, repo_dir: DirectorRepository):
    st.subheader("Agregar nueva película")

    directores = repo_dir.obtener_todos()
    if not directores:
        st.warning("Primero debes cargar al menos un director.")
        return

    # Construir mapa id → nombre para el selectbox
    mapa_directores = {d.id: d.nombre_completo() for d in directores}

    with st.form("form_pelicula"):
        titulo     = st.text_input("Título *")
        genero     = st.selectbox("Género", list(Pelicula.GENEROS_VALIDOS))
        duracion   = st.number_input("Duración (minutos) *", min_value=1, value=90)
        anio       = st.number_input("Año de estreno *", min_value=1888,
                                      max_value=datetime.now().year + 2,
                                      value=datetime.now().year)
        id_dir     = st.selectbox("Director *", options=list(mapa_directores.keys()),
                                   format_func=lambda x: mapa_directores[x])
        enviado    = st.form_submit_button("Guardar película")

    if enviado:
        errores = validar_pelicula(titulo, duracion, anio)
        if errores:
            for e in errores:
                st.error(e)
        else:
            nueva = Pelicula(
                id=None, titulo=titulo.strip(), genero=genero,
                duracion_min=int(duracion), anio_estreno=int(anio),
                id_director=id_dir,
            )
            repo_pel.agregar(nueva)
            st.success(f"Película '{nueva.titulo}' guardada con ID {nueva.id}.")
            st.rerun()


def seccion_eliminar(repo_pel: PeliculaRepository):
    st.subheader("Eliminar película")

    todas = repo_pel.obtener_todas_con_director()
    if not todas:
        st.info("No hay películas registradas.")
        return

    mapa = {p.id: f"[{p.id}] {p.titulo}" for p in todas}
    id_sel = st.selectbox("Seleccionar película", options=list(mapa.keys()),
                           format_func=lambda x: mapa[x])

    if st.button("Eliminar", type="primary"):
        if repo_pel.eliminar(id_sel):
            st.success("Película eliminada.")
            st.rerun()
        else:
            st.error("No se pudo eliminar.")


# ── Punto de entrada de la sección ──────────────────────────────────────────

def seccion_modificar(repo_pel: PeliculaRepository, repo_dir: DirectorRepository):
    st.subheader("Modificar película")

    todas = repo_pel.obtener_todas_con_director()
    if not todas:
        st.info("No hay películas registradas.")
        return

    mapa = {p.id: p.titulo for p in todas}
    id_sel = st.selectbox("Seleccionar película", options=list(mapa.keys()),
                           format_func=lambda x: mapa[x], key="mod_pel")

    pelicula = repo_pel.obtener_por_id(id_sel)
    if not pelicula:
        return

    directores = repo_dir.obtener_todos()
    mapa_directores = {d.id: d.nombre_completo() for d in directores}

    with st.form("form_mod_pelicula"):
        titulo     = st.text_input("Título *", value=pelicula.titulo)
        genero     = st.selectbox("Género", list(Pelicula.GENEROS_VALIDOS),
                                   index=list(Pelicula.GENEROS_VALIDOS).index(pelicula.genero) if pelicula.genero in Pelicula.GENEROS_VALIDOS else 0)
        duracion   = st.number_input("Duración (minutos) *", min_value=1,
                                      value=pelicula.duracion_min or 90)
        anio       = st.number_input("Año de estreno *", min_value=1888,
                                      max_value=datetime.now().year + 2,
                                      value=pelicula.anio_estreno or datetime.now().year)
        id_dir     = st.selectbox("Director *", options=list(mapa_directores.keys()),
                                   format_func=lambda x: mapa_directores[x],
                                   index=list(mapa_directores.keys()).index(pelicula.id_director) if pelicula.id_director in mapa_directores else 0)
        enviado    = st.form_submit_button("Guardar cambios")

    if enviado:
        errores = validar_pelicula(titulo, duracion, anio)
        if errores:
            for e in errores:
                st.error(e)
        else:
            pelicula.titulo = titulo.strip()
            pelicula.genero = genero
            pelicula.duracion_min = int(duracion)
            pelicula.anio_estreno = int(anio)
            pelicula.id_director = id_dir
            if repo_pel.actualizar(pelicula):
                st.success("Película actualizada.")
                st.rerun()
            else:
                st.error("No se pudo actualizar.")


def render(repo_pel: PeliculaRepository, repo_dir: DirectorRepository):
    st.header("🎬 Gestión de Películas")

    tab_lista, tab_alta, tab_mod, tab_baja = st.tabs(
        ["Ver listado", "Agregar", "Modificar", "Eliminar"]
    )

    with tab_lista:
        seccion_listado(repo_pel)
    with tab_alta:
        seccion_alta(repo_pel, repo_dir)
    with tab_mod:
        seccion_modificar(repo_pel, repo_dir)
    with tab_baja:
        seccion_eliminar(repo_pel)
