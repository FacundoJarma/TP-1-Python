import streamlit as st

from models.sala import Sala
from repositories.sala_repository import SalaRepository
from theme import section_header, metric_row


TECNOLOGIAS = ["2D", "3D", "IMAX", "4DX"]


# ── Validación ────────────────────────────────────────────────────────────────

def validar_sala(nombre: str, capacidad: int) -> list[str]:
    errores = []
    if not nombre.strip():
        errores.append("El nombre de la sala no puede estar vacío.")
    if capacidad <= 0:
        errores.append("La capacidad debe ser mayor a 0.")
    return errores


# ── Listado ───────────────────────────────────────────────────────────────────

def seccion_listado(repo: SalaRepository):
    todas = repo.obtener_todos()

    # Métricas
    total    = len(todas)
    cap_total = sum(s.capacidad for s in todas if s.capacidad)
    premium  = sum(1 for s in todas if s.es_tecnologia_premium())
    metric_row([
        {"label": "Salas registradas",   "value": str(total)},
        {"label": "Butacas totales",      "value": str(cap_total)},
        {"label": "Salas premium",        "value": str(premium)},
    ])

    st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)

    # Filtros
    col1, col2 = st.columns([2, 1])
    with col1:
        tec_sel = st.selectbox("Tecnología", ["Todas"] + TECNOLOGIAS)
    with col2:
        solo_gran_cap = st.checkbox("Solo gran capacidad (≥150)")

    resultado = []
    for s in todas:
        if tec_sel != "Todas" and s.tipo_tecnologia != tec_sel:
            continue
        if solo_gran_cap and not s.es_gran_capacidad():
            continue
        resultado.append(s)

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)

    if resultado:
        filas = [{
            "ID":         s.id,
            "Sala":       s.nombre_sala,
            "Capacidad":  s.capacidad if s.capacidad is not None else "—",
            "Tecnología": s.tipo_tecnologia or "—",
            "Gran Cap.":  "✓ Sí" if s.es_gran_capacidad() else "No",
            "Premium":    "⭐ Sí" if s.es_tecnologia_premium() else "No",
            "Categoría":  s.categoria(),
        } for s in resultado]
        st.dataframe(filas, use_container_width=True, hide_index=True)
        cap_filtrada = sum(s.capacidad for s in resultado if s.capacidad)
        st.caption(f"{len(resultado)} sala(s) · Capacidad total: {cap_filtrada} butacas.")
    else:
        st.info("No hay salas que coincidan con los filtros.")


# ── Alta ──────────────────────────────────────────────────────────────────────

def seccion_alta(repo: SalaRepository):
    with st.form("form_sala", border=False):
        col1, col2 = st.columns(2)
        with col1:
            nombre    = st.text_input("Nombre de la sala *")
            capacidad = st.number_input("Capacidad (butacas) *", min_value=1, value=100)
        with col2:
            tecnologia = st.selectbox("Tipo de tecnología", TECNOLOGIAS)

        enviado = st.form_submit_button("Guardar sala", use_container_width=True)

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
            st.success(f"✓ Sala '{nueva.nombre_sala}' guardada correctamente.")
            st.rerun()


# ── Modificar ─────────────────────────────────────────────────────────────────

def seccion_modificar(repo: SalaRepository):
    todas = repo.obtener_todos()
    if not todas:
        st.info("No hay salas registradas.")
        return

    mapa = {s.id: f"{s.nombre_sala} — {s.tipo_tecnologia or '?'}" for s in todas}
    id_sel = st.selectbox("Seleccionar sala", options=list(mapa.keys()),
                          format_func=lambda x: mapa[x], key="mod_sala")

    sala = repo.obtener_por_id(id_sel)
    if not sala:
        return

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    with st.form("form_mod_sala", border=False):
        col1, col2 = st.columns(2)
        with col1:
            nombre    = st.text_input("Nombre de la sala *", value=sala.nombre_sala)
            capacidad = st.number_input("Capacidad (butacas) *", min_value=1,
                                        value=sala.capacidad or 100)
        with col2:
            tecnologia = st.selectbox(
                "Tipo de tecnología", TECNOLOGIAS,
                index=TECNOLOGIAS.index(sala.tipo_tecnologia) if sala.tipo_tecnologia in TECNOLOGIAS else 0,
            )

        enviado = st.form_submit_button("Guardar cambios", use_container_width=True)

    if enviado:
        errores = validar_sala(nombre, capacidad)
        if errores:
            for e in errores:
                st.error(e)
        else:
            sala.nombre_sala     = nombre.strip()
            sala.capacidad       = int(capacidad)
            sala.tipo_tecnologia = tecnologia
            if repo.actualizar(sala):
                st.success("✓ Sala actualizada.")
                st.rerun()
            else:
                st.error("No se pudo actualizar.")


# ── Eliminar ──────────────────────────────────────────────────────────────────

def seccion_eliminar(repo: SalaRepository):
    todas = repo.obtener_todos()
    if not todas:
        st.info("No hay salas registradas.")
        return

    mapa = {s.id: f"[{s.id}] {s.nombre_sala}" for s in todas}
    id_sel = st.selectbox("Seleccionar sala a eliminar", options=list(mapa.keys()),
                          format_func=lambda x: mapa[x])

    sala = next((s for s in todas if s.id == id_sel), None)
    if sala:
        st.markdown(f"""
        <div style="background:#1a0f0f;border:1px solid #C0392B33;border-radius:8px;padding:1rem 1.2rem;margin:0.8rem 0;">
            <div style="color:#C0392B;font-size:0.75rem;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:4px;">Confirmar eliminación</div>
            <div style="color:#E8E8E8;font-weight:600;">{sala.nombre_sala}</div>
            <div style="color:#888;font-size:0.82rem;">{sala.tipo_tecnologia or '—'} · {sala.capacidad or '—'} butacas · {sala.categoria()}</div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Eliminar sala", type="primary"):
        if repo.eliminar(id_sel):
            st.success("Sala eliminada.")
            st.rerun()
        else:
            st.error("No se pudo eliminar.")


# ── Render ────────────────────────────────────────────────────────────────────

def render(repo: SalaRepository):
    section_header("🏛️", "Administración de Salas", "Infraestructura y tecnología disponible")

    tab_lista, tab_alta, tab_mod, tab_baja = st.tabs(
        ["  Ver salas  ", "  Agregar  ", "  Modificar  ", "  Eliminar  "]
    )

    with tab_lista:
        seccion_listado(repo)
    with tab_alta:
        seccion_alta(repo)
    with tab_mod:
        seccion_modificar(repo)
    with tab_baja:
        seccion_eliminar(repo)
