import streamlit as st

from models.director import Director
from repositories.director_repository import DirectorRepository



def validar_director(nombre: str, apellido: str) -> list[str]:
    errores = []
    if not nombre.strip():
        errores.append("El nombre no puede estar vacío.")
    if not apellido.strip():
        errores.append("El apellido no puede estar vacío.")
    return errores


def construir_tabla(directores: list[Director]) -> list[dict]:
    filas = []
    for d in directores:
        filas.append({
            "ID":            d.id,
            "Nombre":        d.nombre_completo(),
            "Nacionalidad":  d.nacionalidad or "—",
            "Latinoamericano": "Sí" if d.es_latinoamericano() else "No",
        })
    return filas


def seccion_listado(repo: DirectorRepository):
    st.subheader("Directorio de cineastas")

    todos = repo.obtener_todos()

    # Filtro por nacionalidad
    nacionalidades = sorted({d.nacionalidad for d in todos if d.nacionalidad})
    nac_sel = st.selectbox("Filtrar por nacionalidad", ["Todas"] + nacionalidades)

    # Filtro latinoamericano
    solo_latam = st.checkbox("Solo latinoamericanos")

    # Aplicar filtros con bucle
    resultado = []
    for d in todos:
        if nac_sel != "Todas" and d.nacionalidad != nac_sel:
            continue
        if solo_latam and not d.es_latinoamericano():
            continue
        resultado.append(d)

    if resultado:
        st.dataframe(construir_tabla(resultado), use_container_width=True)
        st.caption(f"{len(resultado)} director(es) encontrado(s).")
    else:
        st.info("No hay directores que coincidan con los filtros.")


def seccion_alta(repo: DirectorRepository):
    st.subheader("Agregar nuevo director")

    with st.form("form_director"):
        nombre       = st.text_input("Nombre *")
        apellido     = st.text_input("Apellido *")
        nacionalidad = st.text_input("Nacionalidad")
        enviado      = st.form_submit_button("Guardar director")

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
            st.success(f"Director '{nuevo.nombre_completo()}' guardado con ID {nuevo.id}.")
            st.rerun()


def seccion_eliminar(repo: DirectorRepository):
    st.subheader("Eliminar director")

    todos = repo.obtener_todos()
    if not todos:
        st.info("No hay directores registrados.")
        return

    mapa = {d.id: d.nombre_completo() for d in todos}
    id_sel = st.selectbox("Seleccionar director", options=list(mapa.keys()),
                           format_func=lambda x: mapa[x])

    st.warning("Eliminar un director no elimina sus películas asociadas.")
    if st.button("Eliminar", type="primary"):
        if repo.eliminar(id_sel):
            st.success("Director eliminado.")
            st.rerun()
        else:
            st.error("No se pudo eliminar.")


# ── Punto de entrada de la sección ──────────────────────────────────────────

def seccion_modificar(repo: DirectorRepository):
    st.subheader("Modificar director")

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

    with st.form("form_mod_director"):
        nombre       = st.text_input("Nombre *", value=director.nombre)
        apellido     = st.text_input("Apellido *", value=director.apellido)
        nacionalidad = st.text_input("Nacionalidad", value=director.nacionalidad or "")
        enviado      = st.form_submit_button("Guardar cambios")

    if enviado:
        errores = validar_director(nombre, apellido)
        if errores:
            for e in errores:
                st.error(e)
        else:
            director.nombre = nombre.strip()
            director.apellido = apellido.strip()
            director.nacionalidad = nacionalidad.strip() or None
            if repo.actualizar(director):
                st.success("Director actualizado.")
                st.rerun()
            else:
                st.error("No se pudo actualizar.")


def render(repo: DirectorRepository):
    st.header("🎥 Directorio de Cineastas")

    tab_lista, tab_alta, tab_mod, tab_baja = st.tabs(
        ["Ver listado", "Agregar", "Modificar", "Eliminar"]
    )

    with tab_lista:
        seccion_listado(repo)
    with tab_alta:
        seccion_alta(repo)
    with tab_mod:
        seccion_modificar(repo)
    with tab_baja:
        seccion_eliminar(repo)
