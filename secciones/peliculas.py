import streamlit as st
from datetime import datetime

from models.pelicula import Pelicula
from repositories.pelicula_repository import PeliculaRepository
from repositories.director_repository import DirectorRepository
from theme import section_header, metric_row, badge


# ── Validación ────────────────────────────────────────────────────────────────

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


# ── Listado ───────────────────────────────────────────────────────────────────

def seccion_listado(repo_pel: PeliculaRepository):
    todas = repo_pel.obtener_todas_con_director()

    # Métricas resumen
    total = len(todas)
    clasicas = sum(1 for p in todas if p.es_estreno_clasico())
    generos_unicos = len({p.genero for p in todas if p.genero})
    metric_row([
        {"label": "Películas en catálogo", "value": str(total)},
        {"label": "Estrenos clásicos",     "value": str(clasicas)},
        {"label": "Géneros distintos",     "value": str(generos_unicos)},
    ])

    st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)

    # Filtros
    col1, col2 = st.columns([2, 1])
    with col1:
        generos_disponibles = sorted({p.genero for p in todas if p.genero})
        genero_sel = st.selectbox("Género", ["Todos"] + generos_disponibles)
    with col2:
        solo_clasicas = st.checkbox("Solo clásicos (>20 años)")

    # Aplicar filtros
    resultado = []
    for p in todas:
        if genero_sel != "Todos" and p.genero != genero_sel:
            continue
        if solo_clasicas and not p.es_estreno_clasico():
            continue
        resultado.append(p)

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)

    if resultado:
        filas = []
        for p in resultado:
            filas.append({
                "ID":       p.id,
                "Título":   p.titulo,
                "Género":   p.genero or "—",
                "Duración": p.duracion_formateada(),
                "Año":      p.anio_estreno or "—",
                "Director": p.director_nombre or "—",
                "Clásico":  "⭐ Sí" if p.es_estreno_clasico() else "No",
            })
        st.dataframe(filas, use_container_width=True, hide_index=True)
        st.caption(f"{len(resultado)} película(s) encontrada(s).")
    else:
        st.info("No hay películas que coincidan con los filtros.")


# ── Alta ──────────────────────────────────────────────────────────────────────

def seccion_alta(repo_pel: PeliculaRepository, repo_dir: DirectorRepository):
    directores = repo_dir.obtener_todos()
    if not directores:
        st.warning("Primero cargá al menos un director.")
        return

    mapa_directores = {d.id: d.nombre_completo() for d in directores}

    with st.form("form_pelicula", border=False):
        col1, col2 = st.columns(2)
        with col1:
            titulo   = st.text_input("Título *")
            duracion = st.number_input("Duración (minutos) *", min_value=1, value=90)
        with col2:
            genero = st.selectbox("Género", sorted(Pelicula.GENEROS_VALIDOS))
            anio   = st.number_input(
                "Año de estreno *",
                min_value=1888,
                max_value=datetime.now().year + 2,
                value=datetime.now().year,
            )

        id_dir  = st.selectbox(
            "Director *",
            options=list(mapa_directores.keys()),
            format_func=lambda x: mapa_directores[x],
        )
        enviado = st.form_submit_button("Guardar película", use_container_width=True)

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
            st.success(f"✓ '{nueva.titulo}' guardada correctamente.")
            st.rerun()


# ── Modificar ─────────────────────────────────────────────────────────────────

def seccion_modificar(repo_pel: PeliculaRepository, repo_dir: DirectorRepository):
    todas = repo_pel.obtener_todas_con_director()
    if not todas:
        st.info("No hay películas registradas.")
        return

    mapa = {p.id: f"{p.titulo} ({p.anio_estreno or '?'})" for p in todas}
    id_sel = st.selectbox("Seleccionar película", options=list(mapa.keys()),
                          format_func=lambda x: mapa[x], key="mod_pel")

    pelicula = repo_pel.obtener_por_id(id_sel)
    if not pelicula:
        return

    directores = repo_dir.obtener_todos()
    mapa_directores = {d.id: d.nombre_completo() for d in directores}

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    with st.form("form_mod_pelicula", border=False):
        col1, col2 = st.columns(2)
        with col1:
            titulo   = st.text_input("Título *", value=pelicula.titulo)
            duracion = st.number_input("Duración (minutos) *", min_value=1,
                                       value=pelicula.duracion_min or 90)
        with col2:
            generos_list = sorted(Pelicula.GENEROS_VALIDOS)
            genero = st.selectbox(
                "Género", generos_list,
                index=generos_list.index(pelicula.genero) if pelicula.genero in generos_list else 0,
            )
            anio = st.number_input(
                "Año de estreno *", min_value=1888,
                max_value=datetime.now().year + 2,
                value=pelicula.anio_estreno or datetime.now().year,
            )

        ids_dir = list(mapa_directores.keys())
        id_dir = st.selectbox(
            "Director *", options=ids_dir,
            format_func=lambda x: mapa_directores[x],
            index=ids_dir.index(pelicula.id_director) if pelicula.id_director in ids_dir else 0,
        )
        enviado = st.form_submit_button("Guardar cambios", use_container_width=True)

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
                st.success("✓ Película actualizada.")
                st.rerun()
            else:
                st.error("No se pudo actualizar.")


# ── Eliminar ──────────────────────────────────────────────────────────────────

def seccion_eliminar(repo_pel: PeliculaRepository):
    todas = repo_pel.obtener_todas_con_director()
    if not todas:
        st.info("No hay películas registradas.")
        return

    mapa = {p.id: f"[{p.id}] {p.titulo} — {p.director_nombre or 'sin director'}" for p in todas}
    id_sel = st.selectbox("Seleccionar película a eliminar", options=list(mapa.keys()),
                          format_func=lambda x: mapa[x])

    pelicula = next((p for p in todas if p.id == id_sel), None)
    if pelicula:
        st.markdown(f"""
        <div style="background:#1a0f0f;border:1px solid #C0392B33;border-radius:8px;padding:1rem 1.2rem;margin:0.8rem 0;">
            <div style="color:#C0392B;font-size:0.75rem;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:4px;">Confirmar eliminación</div>
            <div style="color:#E8E8E8;font-weight:600;">{pelicula.titulo}</div>
            <div style="color:#888;font-size:0.82rem;">{pelicula.genero or '—'} · {pelicula.anio_estreno or '—'} · {pelicula.director_nombre or '—'}</div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Eliminar película", type="primary"):
        if repo_pel.eliminar(id_sel):
            st.success("Película eliminada.")
            st.rerun()
        else:
            st.error("No se pudo eliminar.")


# ── Render ────────────────────────────────────────────────────────────────────

def render(repo_pel: PeliculaRepository, repo_dir: DirectorRepository):
    section_header("🎬", "Gestión de Películas", "Catálogo completo de la cartelera")

    tab_lista, tab_alta, tab_mod, tab_baja = st.tabs(
        ["  Ver catálogo  ", "  Agregar  ", "  Modificar  ", "  Eliminar  "]
    )

    with tab_lista:
        seccion_listado(repo_pel)
    with tab_alta:
        seccion_alta(repo_pel, repo_dir)
    with tab_mod:
        seccion_modificar(repo_pel, repo_dir)
    with tab_baja:
        seccion_eliminar(repo_pel)
