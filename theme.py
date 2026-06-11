"""
theme.py — CineMaster Pro
Inyecta el CSS global con estética de cine noir: fondo oscuro, dorado, tipografía clara.
"""

import streamlit as st


CINEMA_CSS = """
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;500;600&display=swap');

/* ── Paleta ──
   #0D0D0D  fondo principal
   #161616  sidebar / cards
   #1F1F1F  inputs / bordes suaves
   #D4AF37  dorado marquesina
   #E8E8E8  texto principal
   #888888  texto secundario
   #C0392B  rojo error/eliminar
*/

/* Reset general */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0D0D0D !important;
    color: #E8E8E8 !important;
}

[data-testid="stSidebar"] {
    background-color: #111111 !important;
    border-right: 1px solid #2a2a2a;
}

/* ── Título principal ── */
[data-testid="stAppViewContainer"] h1 {
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 3rem !important;
    letter-spacing: 0.12em;
    color: #D4AF37 !important;
    text-transform: uppercase;
    margin-bottom: 0 !important;
}

/* ── Headers de sección ── */
h2, h3 {
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    color: #E8E8E8 !important;
    letter-spacing: 0.02em;
}

/* Subtítulo dorado pequeño */
[data-testid="stCaption"] {
    color: #888888 !important;
    font-size: 0.78rem !important;
}

/* ── Sidebar radio ── */
[data-testid="stSidebar"] label {
    color: #888888 !important;
    font-size: 0.8rem !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > div > label {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 500;
    color: #E8E8E8 !important;
    text-transform: none;
    letter-spacing: normal;
    padding: 0.4rem 0;
}

/* ── Tabs ── */
[data-testid="stTabs"] [role="tab"] {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    color: #888888 !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    padding: 0.5rem 1.2rem !important;
    border-bottom: 2px solid transparent !important;
}

[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    color: #D4AF37 !important;
    border-bottom: 2px solid #D4AF37 !important;
    background: transparent !important;
}

/* ── Inputs ── */
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] > div > div {
    background-color: #1F1F1F !important;
    border: 1px solid #333 !important;
    color: #E8E8E8 !important;
    border-radius: 6px !important;
}

[data-testid="stTextInput"] input:focus,
[data-testid="stNumberInput"] input:focus {
    border-color: #D4AF37 !important;
    box-shadow: 0 0 0 2px rgba(212,175,55,0.15) !important;
}

/* Labels de inputs */
[data-testid="stTextInput"] label,
[data-testid="stNumberInput"] label,
[data-testid="stSelectbox"] label,
[data-testid="stCheckbox"] label {
    color: #888888 !important;
    font-size: 0.78rem !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 500 !important;
}

/* ── Botones ── */
[data-testid="stFormSubmitButton"] button,
button[kind="primary"] {
    background-color: #D4AF37 !important;
    color: #0D0D0D !important;
    border: none !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    border-radius: 4px !important;
    padding: 0.5rem 1.5rem !important;
    transition: opacity 0.15s;
}

[data-testid="stFormSubmitButton"] button:hover,
button[kind="primary"]:hover {
    opacity: 0.85 !important;
}

button[kind="secondary"] {
    background-color: transparent !important;
    border: 1px solid #333 !important;
    color: #E8E8E8 !important;
    border-radius: 4px !important;
}

/* Botón de eliminar — rojo */
button[kind="primary"].eliminar {
    background-color: #C0392B !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border: 1px solid #2a2a2a !important;
    border-radius: 8px !important;
    overflow: hidden;
}

/* ── Alertas ── */
[data-testid="stAlert"] {
    border-radius: 6px !important;
    border-left-width: 3px !important;
}

/* ── Métricas (usadas en dashboard) ── */
[data-testid="stMetric"] {
    background-color: #161616;
    border: 1px solid #2a2a2a;
    border-radius: 8px;
    padding: 1rem 1.2rem;
}

[data-testid="stMetricLabel"] {
    color: #888888 !important;
    font-size: 0.75rem !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

[data-testid="stMetricValue"] {
    color: #D4AF37 !important;
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 2rem !important;
    letter-spacing: 0.05em;
}

/* ── Divider ── */
hr {
    border-color: #2a2a2a !important;
}

/* ── Checkbox ── */
[data-testid="stCheckbox"] svg {
    fill: #D4AF37 !important;
}
</style>
"""


SIDEBAR_LOGO = """
<div style="
    padding: 1.5rem 1rem 1rem;
    text-align: center;
    border-bottom: 1px solid #2a2a2a;
    margin-bottom: 1rem;
">
    <div style="font-family:'Bebas Neue',sans-serif; font-size:1.8rem; color:#D4AF37; letter-spacing:0.1em;">
        🎬 CINEMASTER
    </div>
    <div style="font-size:0.7rem; color:#555; text-transform:uppercase; letter-spacing:0.15em; margin-top:-4px;">
        Pro · Gestión de Cine
    </div>
</div>
"""


def apply_theme():
    """Inyecta el CSS y el logo en la sidebar."""
    st.markdown(CINEMA_CSS, unsafe_allow_html=True)
    st.sidebar.markdown(SIDEBAR_LOGO, unsafe_allow_html=True)


def section_header(icon: str, title: str, subtitle: str = ""):
    """Header de sección con línea dorada."""
    st.markdown(f"""
    <div style="margin-bottom:1.5rem;">
        <div style="font-family:'Bebas Neue',sans-serif; font-size:2rem; color:#D4AF37; letter-spacing:0.08em;">
            {icon} {title.upper()}
        </div>
        {"<div style='color:#888;font-size:0.82rem;text-transform:uppercase;letter-spacing:0.08em;margin-top:-6px;'>" + subtitle + "</div>" if subtitle else ""}
        <div style="height:2px;background:linear-gradient(to right,#D4AF37,transparent);margin-top:8px;"></div>
    </div>
    """, unsafe_allow_html=True)


def metric_row(metrics: list[dict]):
    """
    Muestra una fila de métricas estilizadas.
    metrics = [{"label": "...", "value": "...", "delta": "..."}, ...]
    """
    cols = st.columns(len(metrics))
    for col, m in zip(cols, metrics):
        with col:
            st.metric(label=m["label"], value=m["value"], delta=m.get("delta"))


def badge(text: str, color: str = "#D4AF37") -> str:
    """Retorna HTML de un badge inline."""
    return f'<span style="background:{color}22;color:{color};border:1px solid {color}55;border-radius:4px;padding:2px 8px;font-size:0.72rem;font-weight:600;letter-spacing:0.05em;">{text}</span>'
