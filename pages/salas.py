import streamlit as st

from models.sala import Sala
from repositories.sala_repository import SalaRepository


TECNOLOGIAS = ["2D", "3D", "IMAX", "4DX"]


# ── Helpers de validación ────────────────────────────────────────────────────

def validar_sala(nombre: str, capacidad: int) -> list[str]:
    errores = []
    if not nombre.strip():
        errores.append("El nombre de la sala no puede estar vacío.")
    if capacidad <= 0:
        errores.append("La capacidad debe ser mayor a 0.")
    return errores


# ── Funciones de presentación ────────────────────────────────────────────────

def construir_tabla(salas: list[Sala]) -> list[dict]:
    filas = []
    for s in salas:
        filas.append({
            "ID":          s.id,
            "Sala":        s.nombre_sala,
            "Capacidad":   s.capacidad if s.capacidad is not None else "—",
            "Tecnología":  s.tipo_tecnologia or "—",
            "Gran Cap.":   "Sí" if s.es_gran_capacidad() else "No",
            "Premium":     "Sí" if s.es_tecnologia_premium() else "No",
            "Categoría":   s.categoria(),
        })
    return filas


def seccion_listado(repo: SalaRepository):
    st.subheader("Listado de salas")

    todas = repo.obtener_todos()

    # Filtros
    col1, col2 = st.columns(2)
    with col1:
        tec_sel = st.selectbox("Filtrar por tecnología", ["Todas"] + TECNOLOGIAS)
    with col2:
        solo_gran_cap = st.checkbox("Solo salas de gran capacidad (≥150)")

    # Aplicar filtros con bucle
    resultado = []
    for s in todas:
        if tec_sel != "Todas" and s.tipo_tecnologia != tec_sel:
            continue
        if solo_gran_cap and not s.es_gran_capacidad():
            continue
        resultado.append(s)

    if resultado:
        st.dataframe(construir_tabla(resultado), use_container_width=True)
        capacidad_total = sum(s.capacidad for s in resultado if s.capacidad)
        st.caption(f"{len(resultado)} sala(s) · Capacidad total: {capacidad_total} butacas.")
    else:
        st.info("No hay salas que coincidan con los filtros.")


def seccion_alta(repo: SalaRepository):
    st.subheader("Agregar nueva sala")

    with st.form("form_sala"):
        nombre     = st.text_input("Nombre de la sala *")
        capacidad  = st.number_input("Capacidad (butacas) *", min_value=1, value=100)
        tecnologia = st.selectbox("Tipo de tecnología", TECNOLOGIAS)
        enviado    = st.form_submit_button("Guardar sala")

    if enviado:
        errores = validar_sala(nombre, capacidad)
        if errores:
            for e in errores:
                st.error(e)
        else:
            nueva = Sala(
                id=None,
                nombre_sala=nombre.strip(),
                capacidad=int(capacidad),
                tipo_tecnologia=tecnologia,
            )
            repo.agregar(nueva)
            st.success(f"Sala '{nueva.nombre_sala}' guardada con ID {nueva.id}.")
            st.rerun()


def seccion_eliminar(repo: SalaRepository):
    st.subheader("Eliminar sala")

    todas = repo.obtener_todos()
    if not todas:
        st.info("No hay salas registradas.")
        return

    mapa = {s.id: f"[{s.id}] {s.nombre_sala}" for s in todas}
    id_sel = st.selectbox("Seleccionar sala", options=list(mapa.keys()),
                           format_func=lambda x: mapa[x])

    if st.button("Eliminar", type="primary"):
        if repo.eliminar(id_sel):
            st.success("Sala eliminada.")
            st.rerun()
        else:
            st.error("No se pudo eliminar.")


# ── Punto de entrada de la sección ──────────────────────────────────────────

def seccion_modificar(repo: SalaRepository):
    st.subheader("Modificar sala")

    todas = repo.obtener_todos()
    if not todas:
        st.info("No hay salas registradas.")
        return

    mapa = {s.id: s.nombre_sala for s in todas}
    id_sel = st.selectbox("Seleccionar sala", options=list(mapa.keys()),
                           format_func=lambda x: mapa[x], key="mod_sala")

    sala = repo.obtener_por_id(id_sel)
    if not sala:
        return

    with st.form("form_mod_sala"):
        nombre     = st.text_input("Nombre de la sala *", value=sala.nombre_sala)
        capacidad  = st.number_input("Capacidad (butacas) *", min_value=1,
                                      value=sala.capacidad or 100)
        tecnologia = st.selectbox("Tipo de tecnología", TECNOLOGIAS,
                                   index=TECNOLOGIAS.index(sala.tipo_tecnologia) if sala.tipo_tecnologia in TECNOLOGIAS else 0)
        enviado    = st.form_submit_button("Guardar cambios")

    if enviado:
        errores = validar_sala(nombre, capacidad)
        if errores:
            for e in errores:
                st.error(e)
        else:
            sala.nombre_sala = nombre.strip()
            sala.capacidad = int(capacidad)
            sala.tipo_tecnologia = tecnologia
            if repo.actualizar(sala):
                st.success("Sala actualizada.")
                st.rerun()
            else:
                st.error("No se pudo actualizar.")


def render(repo: SalaRepository):
    st.header("🏛️ Administración de Salas")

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
