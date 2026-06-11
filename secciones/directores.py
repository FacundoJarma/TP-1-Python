import streamlit as st

from models.director import Director
from repositories.director_repository import DirectorRepository
from theme import section_header, metric_row


# ── Validación ────────────────────────────────────────────────────────────────

def validar_director(nombre: str, apellido: str) -> list[str]:
    errores = []
    if not nombre.strip():
        errores.append("El nombre no puede estar vacío.")
    if not apellido.strip():
        errores.append("El apellido no puede estar vacío.")
    return errores


# ── Listado ───────────────────────────────────────────────────────────────────

def seccion_listado(repo: DirectorRepository):
    todos = repo.obtener_todos()

    # Métricas
    total = len(todos)
    latam = sum(1 for d in todos if d.es_latinoamericano())
    metric_row([
        {"label": "Directores registrados", "value": str(total)},
        {"label": "Latinoamericanos",       "value": str(latam)},
    ])

    st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)

    # Filtros
    col1, col2 = st.columns([2, 1])
    with col1:
        nacionalidades = sorted({d.nacionalidad for d in todos if d.nacionalidad})
        nac_sel = st.selectbox("Nacionalidad", ["Todas"] + nacionalidades)
    with col2:
        solo_latam = st.checkbox("Solo latinoamericanos")

    resultado = []
    for d in todos:
        if nac_sel != "Todas" and d.nacionalidad != nac_sel:
            continue
        if solo_latam and not d.es_latinoamericano():
            continue
        resultado.append(d)

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)

    if resultado:
        filas = [{
            "ID":              d.id,
            "Nombre":          d.nombre_completo(),
            "Nacionalidad":    d.nacionalidad or "—",
            "Latinoamericano": "✓ Sí" if d.es_latinoamericano() else "No",
        } for d in resultado]
        st.dataframe(filas, use_container_width=True, hide_index=True)
        st.caption(f"{len(resultado)} director(es) encontrado(s).")
    else:
        st.info("No hay directores que coincidan con los filtros.")


# ── Alta ──────────────────────────────────────────────────────────────────────

def seccion_alta(repo: DirectorRepository):
    with st.form("form_director", border=False):
        col1, col2 = st.columns(2)
        with col1:
            nombre   = st.text_input("Nombre *")
        with col2:
            apellido = st.text_input("Apellido *")

        nacionalidad = st.text_input("Nacionalidad")
        enviado      = st.form_submit_button("Guardar director", use_container_width=True)

    if enviado:
        errores = validar_director(nombre, apellido)
        if errores:
            for e in errores:
                st.error(e)
        else:
            nuevo = Director(
                id=None,
                nombre=nombre.strip(),
                apellido=apellido.strip(),
                nacionalidad=nacionalidad.strip() or None,
            )
            repo.agregar(nuevo)
            st.success(f"✓ '{nuevo.nombre_completo()}' guardado correctamente.")
            st.rerun()


# ── Modificar ─────────────────────────────────────────────────────────────────

def seccion_modificar(repo: DirectorRepository):
    todos = repo.obtener_todos()
    if not todos:
        st.info("No hay directores registrados.")
        return

    mapa = {d.id: d.nombre_completo() for d in todos}
    id_sel = st.selectbox("Seleccionar director", options=list(mapa.keys()),
                          format_func=lambda x: mapa[x], key="mod_dir")

    director = repo.obtener_por_id(id_sel)
    if not director:
        return

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    with st.form("form_mod_director", border=False):
        col1, col2 = st.columns(2)
        with col1:
            nombre   = st.text_input("Nombre *", value=director.nombre)
        with col2:
            apellido = st.text_input("Apellido *", value=director.apellido)

        nacionalidad = st.text_input("Nacionalidad", value=director.nacionalidad or "")
        enviado      = st.form_submit_button("Guardar cambios", use_container_width=True)

    if enviado:
        errores = validar_director(nombre, apellido)
        if errores:
            for e in errores:
                st.error(e)
        else:
            director.nombre       = nombre.strip()
            director.apellido     = apellido.strip()
            director.nacionalidad = nacionalidad.strip() or None
            if repo.actualizar(director):
                st.success("✓ Director actualizado.")
                st.rerun()
            else:
                st.error("No se pudo actualizar.")


# ── Eliminar ──────────────────────────────────────────────────────────────────

def seccion_eliminar(repo: DirectorRepository):
    todos = repo.obtener_todos()
    if not todos:
        st.info("No hay directores registrados.")
        return

    mapa = {d.id: d.nombre_completo() for d in todos}
    id_sel = st.selectbox("Seleccionar director a eliminar", options=list(mapa.keys()),
                          format_func=lambda x: mapa[x])

    director = next((d for d in todos if d.id == id_sel), None)
    if director:
        st.markdown(f"""
        <div style="background:#1a0f0f;border:1px solid #C0392B33;border-radius:8px;padding:1rem 1.2rem;margin:0.8rem 0;">
            <div style="color:#C0392B;font-size:0.75rem;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:4px;">Confirmar eliminación</div>
            <div style="color:#E8E8E8;font-weight:600;">{director.nombre_completo()}</div>
            <div style="color:#888;font-size:0.82rem;">{director.nacionalidad or 'Nacionalidad no especificada'}</div>
            <div style="color:#C0392B;font-size:0.78rem;margin-top:6px;">⚠ Las películas asociadas no serán eliminadas.</div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Eliminar director", type="primary"):
        if repo.eliminar(id_sel):
            st.success("Director eliminado.")
            st.rerun()
        else:
            st.error("No se pudo eliminar.")


# ── Render ────────────────────────────────────────────────────────────────────

def render(repo: DirectorRepository):
    section_header("🎥", "Directorio de Cineastas", "Base de datos de directores")

    tab_lista, tab_alta, tab_mod, tab_baja = st.tabs(
        ["  Ver directorio  ", "  Agregar  ", "  Modificar  ", "  Eliminar  "]
    )

    with tab_lista:
        seccion_listado(repo)
    with tab_alta:
        seccion_alta(repo)
    with tab_mod:
        seccion_modificar(repo)
    with tab_baja:
        seccion_eliminar(repo)
