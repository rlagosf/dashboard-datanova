import pandas as pd
import plotly.express as px
import streamlit as st

from integracion_modelo import cargar_modelo, estimar


# =========================================================
# CONFIGURACIÓN GENERAL
# =========================================================

st.set_page_config(
    page_title="Dashboard Comercial DataNova",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# ESTILOS VISUALES
# =========================================================

st.markdown(
    """
    <style>
        :root {
            --bg-main: #F4F7FB;
            --bg-card: #FFFFFF;
            --bg-soft: #EEF4FF;
            --text-main: #172033;
            --text-muted: #667085;
            --border: #DDE3EC;
            --accent: #4F46E5;
            --accent-soft: #EEF2FF;
            --success: #047857;
            --success-soft: #ECFDF5;
        }

        html, body, [data-testid="stAppViewContainer"] {
            background: var(--bg-main) !important;
            color: var(--text-main) !important;
        }

        .stApp {
            background: var(--bg-main) !important;
            color: var(--text-main) !important;
        }

        /* Barra superior de Streamlit */
        header[data-testid="stHeader"] {
            background: #FFFFFF !important;
            border-bottom: 1px solid var(--border) !important;
        }

        header[data-testid="stHeader"] * {
            color: var(--text-main) !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: #FFFFFF !important;
            border-right: 1px solid var(--border) !important;
        }

        section[data-testid="stSidebar"] * {
            color: var(--text-main) !important;
        }

        /* Evita fondos negros heredados en widgets */
        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div,
        div[data-baseweb="base-input"] > div {
            background-color: #FFFFFF !important;
            color: var(--text-main) !important;
            border-color: var(--border) !important;
        }

        div[data-baseweb="select"] span,
        div[data-baseweb="select"] input,
        div[data-baseweb="input"] input,
        div[data-baseweb="base-input"] input {
            color: var(--text-main) !important;
        }

        /* Tags del multiselect */
        span[data-baseweb="tag"] {
            background-color: #E8EEFF !important;
            color: #293056 !important;
            border-radius: 8px !important;
        }

        span[data-baseweb="tag"] * {
            color: #293056 !important;
        }

        .block-container {
            max-width: 1480px;
            padding-top: 1.6rem;
            padding-bottom: 3rem;
        }

        .main-title {
            font-size: 2.35rem;
            font-weight: 800;
            color: var(--text-main);
            line-height: 1.15;
            margin-bottom: 0.35rem;
        }

        .subtitle {
            font-size: 1rem;
            color: var(--text-muted);
            margin-bottom: 1.1rem;
        }

        .section-title {
            font-size: 1.35rem;
            font-weight: 750;
            color: var(--text-main);
            margin-top: 0.8rem;
            margin-bottom: 0.65rem;
        }

        .kpi-card {
            background: var(--bg-card);
            padding: 1.25rem;
            border-radius: 16px;
            border: 1px solid var(--border);
            box-shadow: 0 6px 16px rgba(23, 32, 51, 0.06);
            text-align: center;
            min-height: 120px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .kpi-title {
            font-size: 0.95rem;
            font-weight: 650;
            color: var(--text-muted);
            margin-bottom: 0.5rem;
        }

        .kpi-value {
            font-size: 1.75rem;
            font-weight: 800;
            color: var(--text-main);
        }

        .active-filter-box {
            background: var(--accent-soft);
            border: 1px solid #C7D2FE;
            border-left: 5px solid var(--accent);
            padding: 0.8rem 1rem;
            border-radius: 10px;
            color: #27315E;
            margin: 0.5rem 0 1.2rem 0;
            font-size: 0.95rem;
        }

        .product-filter-box {
            background: #FFFFFF;
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 0.85rem 1rem;
            box-shadow: 0 4px 12px rgba(23, 32, 51, 0.05);
        }

        .product-filter-title {
            font-size: 0.98rem;
            font-weight: 750;
            color: var(--text-main);
            margin-bottom: 0.4rem;
        }

        .prediction-card {
            background: var(--success-soft);
            padding: 1.55rem;
            border-radius: 16px;
            border: 1px solid #A7F3D0;
            box-shadow: 0 6px 16px rgba(4, 120, 87, 0.07);
            text-align: center;
            margin-top: 1rem;
            margin-bottom: 1rem;
        }

        .prediction-title {
            font-size: 0.95rem;
            font-weight: 750;
            color: var(--success);
            margin-bottom: 0.45rem;
        }

        .prediction-value {
            font-size: 2.25rem;
            font-weight: 850;
            color: #065F46;
        }

        div[data-testid="stPlotlyChart"] {
            background: #FFFFFF !important;
            border-radius: 16px;
            padding: 0.4rem;
            border: 1px solid var(--border);
            box-shadow: 0 4px 14px rgba(23, 32, 51, 0.05);
        }

        /* Texto general de Streamlit */
        [data-testid="stMarkdownContainer"],
        [data-testid="stCaptionContainer"],
        [data-testid="stText"],
        label,
        p,
        h1, h2, h3, h4, h5, h6 {
            color: var(--text-main) !important;
        }

        /* Dataframe y expanders */
        div[data-testid="stDataFrame"],
        details[data-testid="stExpander"] {
            background: #FFFFFF !important;
            border-radius: 12px;
        }

        /* Checkbox */
        div[data-testid="stCheckbox"] label {
            color: var(--text-main) !important;
            font-weight: 600;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# CARGA DE DATOS Y MODELO
# =========================================================

@st.cache_data
def cargar_datos():
    return pd.read_csv("datanova_ventas.csv")


@st.cache_resource
def obtener_modelo():
    return cargar_modelo()


df = cargar_datos()

try:
    modelo = obtener_modelo()
except Exception as error:
    st.error(f"No fue posible cargar el modelo predictivo: {error}")
    st.stop()

productos_disponibles = sorted(df["producto"].unique())
canales_disponibles = sorted(df["canal"].unique())


# =========================================================
# SIDEBAR: FILTROS GENERALES
# =========================================================

st.sidebar.title("🔎 Panel de filtros")

st.sidebar.subheader("Canal")
canal_seleccionado = st.sidebar.multiselect(
    "Seleccionar canal",
    options=canales_disponibles,
    default=canales_disponibles,
)

semana_minima = int(df["semana"].min())
semana_maxima = int(df["semana"].max())

st.sidebar.subheader("Período")
rango_semanas = st.sidebar.slider(
    "Rango de semanas",
    min_value=semana_minima,
    max_value=semana_maxima,
    value=(semana_minima, semana_maxima),
)

st.sidebar.divider()
st.sidebar.caption(f"Dataset original: {len(df)} registros")


# =========================================================
# ENCABEZADO Y FILTRO DE PRODUCTOS
# =========================================================

col_encabezado, col_productos = st.columns([4.3, 1.4], gap="large")

with col_encabezado:
    st.markdown(
        '<div class="main-title">📊 Dashboard Comercial DataNova</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="subtitle">'
        'Análisis interactivo de ingresos, unidades y comportamiento comercial '
        'por producto, canal y semana.'
        '</div>',
        unsafe_allow_html=True,
    )

with col_productos:
    st.markdown('<div class="product-filter-box">', unsafe_allow_html=True)
    st.markdown(
        '<div class="product-filter-title">🧩 Productos incluidos</div>',
        unsafe_allow_html=True,
    )
    producto_p10 = st.checkbox("P10", value=True, key="filtro_p10")
    producto_p11 = st.checkbox("P11", value=True, key="filtro_p11")
    producto_p12 = st.checkbox("P12", value=True, key="filtro_p12")
    st.markdown('</div>', unsafe_allow_html=True)

producto_seleccionado = []
if producto_p10:
    producto_seleccionado.append("P10")
if producto_p11:
    producto_seleccionado.append("P11")
if producto_p12:
    producto_seleccionado.append("P12")

if not producto_seleccionado:
    st.warning("Debe seleccionar al menos un producto para visualizar resultados.")
    st.stop()

if not canal_seleccionado:
    st.warning("Debe seleccionar al menos un canal.")
    st.stop()


# =========================================================
# APLICACIÓN DE FILTROS
# =========================================================

df_filtrado = df[
    df["producto"].isin(producto_seleccionado)
    & df["canal"].isin(canal_seleccionado)
    & df["semana"].between(rango_semanas[0], rango_semanas[1])
].copy()

if df_filtrado.empty:
    st.warning("No existen registros para la combinación de filtros seleccionada.")
    st.stop()

productos_texto = ", ".join(producto_seleccionado)
canales_texto = ", ".join(canal_seleccionado)

st.markdown(
    f"""
    <div class="active-filter-box">
        <strong>Filtros activos:</strong>
        Productos: <strong>{productos_texto}</strong>
        &nbsp; | &nbsp;
        Canales: <strong>{canales_texto}</strong>
        &nbsp; | &nbsp;
        Semanas: <strong>{rango_semanas[0]} a {rango_semanas[1]}</strong>
        &nbsp; | &nbsp;
        Registros: <strong>{len(df_filtrado)}</strong>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# INDICADORES
# =========================================================

ingresos_totales = df_filtrado["ingresos"].sum()
unidades_totales = df_filtrado["unidades"].sum()
precio_promedio = df_filtrado["precio_unitario"].mean()

st.markdown('<div class="section-title">Indicadores comerciales</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">💰 Ingresos totales</div>
            <div class="kpi-value">{ingresos_totales:,.2f} u.m.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">📦 Unidades totales</div>
            <div class="kpi-value">{unidades_totales:,.0f}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">🏷️ Precio unitario promedio</div>
            <div class="kpi-value">{precio_promedio:,.2f} u.m.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()


# =========================================================
# GRÁFICO 1: EVOLUCIÓN SEMANAL DE INGRESOS
# =========================================================

st.markdown(
    '<div class="section-title">📈 Evolución semanal de ingresos</div>',
    unsafe_allow_html=True,
)

ingresos_semana = (
    df_filtrado.groupby(["semana", "periodo_etiqueta"], as_index=False)["ingresos"]
    .sum()
    .sort_values("semana")
)

fig_ingresos_semana = px.area(
    ingresos_semana,
    x="periodo_etiqueta",
    y="ingresos",
    markers=True,
    labels={
        "periodo_etiqueta": "Semana",
        "ingresos": "Ingresos (u.m.)",
    },
    color_discrete_sequence=["#4F46E5"],
)

fig_ingresos_semana.update_traces(
    line=dict(width=3.5, color="#4F46E5"),
    fillcolor="rgba(79, 70, 229, 0.20)",
    marker=dict(
        size=9,
        color="#4F46E5",
        line=dict(width=2, color="#FFFFFF"),
    ),
    hovertemplate=(
        "<b>%{x}</b><br>"
        "Ingresos: <b>%{y:,.2f} u.m.</b>"
        "<extra></extra>"
    ),
)

fig_ingresos_semana.update_layout(
    xaxis_title="Semana",
    yaxis_title="Ingresos (u.m.)",
    hovermode="x",
    hoverlabel=dict(
        bgcolor="#172033",
        bordercolor="#4F46E5",
        font=dict(size=14, color="#FFFFFF"),
    ),
    margin=dict(l=30, r=30, t=20, b=30),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(color="#172033"),
)

fig_ingresos_semana.update_xaxes(
    showspikes=True,
    spikecolor="#4F46E5",
    spikethickness=1.5,
    spikedash="dot",
    spikesnap="cursor",
    showline=True,
    linecolor="#CBD5E1",
    tickfont=dict(color="#475467"),
    title_font=dict(color="#344054"),
)

fig_ingresos_semana.update_yaxes(
    gridcolor="#EAEFF5",
    zeroline=False,
    tickfont=dict(color="#475467"),
    title_font=dict(color="#344054"),
)

st.plotly_chart(fig_ingresos_semana, use_container_width=True)


# =========================================================
# GRÁFICOS SECUNDARIOS
# =========================================================

col_grafico1, col_grafico2 = st.columns(2, gap="large")

with col_grafico1:
    st.markdown(
        '<div class="section-title">📦 Ingresos por producto</div>',
        unsafe_allow_html=True,
    )

    ingresos_producto = (
        df_filtrado.groupby("producto", as_index=False)["ingresos"]
        .sum()
        .sort_values("ingresos", ascending=False)
    )

    fig_producto = px.bar(
        ingresos_producto,
        x="producto",
        y="ingresos",
        color="producto",
        text_auto=".3s",
        labels={
            "producto": "Producto",
            "ingresos": "Ingresos (u.m.)",
        },
        color_discrete_map={
            "P10": "#2563EB",
            "P11": "#7C3AED",
            "P12": "#EC4899",
        },
    )

    fig_producto.update_traces(
        hovertemplate=(
            "<b>Producto %{x}</b><br>"
            "Ingresos: <b>%{y:,.2f} u.m.</b>"
            "<extra></extra>"
        )
    )

    fig_producto.update_layout(
        showlegend=False,
        xaxis_title="Producto",
        yaxis_title="Ingresos (u.m.)",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#172033"),
        margin=dict(l=25, r=20, t=20, b=25),
    )

    fig_producto.update_xaxes(
        tickfont=dict(color="#475467"),
        title_font=dict(color="#344054"),
    )
    fig_producto.update_yaxes(
        gridcolor="#EAEFF5",
        tickfont=dict(color="#475467"),
        title_font=dict(color="#344054"),
    )

    st.plotly_chart(fig_producto, use_container_width=True)

with col_grafico2:
    st.markdown(
        '<div class="section-title">🌐 Participación de ingresos por canal</div>',
        unsafe_allow_html=True,
    )

    ingresos_canal = (
        df_filtrado.groupby("canal", as_index=False)["ingresos"]
        .sum()
        .sort_values("ingresos", ascending=False)
    )

    fig_canal = px.pie(
        ingresos_canal,
        names="canal",
        values="ingresos",
        hole=0.48,
        color="canal",
        color_discrete_map={
            "Web": "#10B981",
            "Tienda": "#F59E0B",
        },
    )

    fig_canal.update_traces(
        textposition="inside",
        textinfo="percent+label",
        textfont=dict(color="#FFFFFF", size=14),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Ingresos: <b>%{value:,.2f} u.m.</b><br>"
            "Participación: <b>%{percent}</b>"
            "<extra></extra>"
        ),
    )

    fig_canal.update_layout(
        paper_bgcolor="#FFFFFF",
        font=dict(color="#172033"),
        margin=dict(l=20, r=20, t=20, b=20),
        legend=dict(font=dict(color="#344054")),
    )

    st.plotly_chart(fig_canal, use_container_width=True)


# =========================================================
# MODELO PREDICTIVO
# =========================================================

st.divider()

st.markdown(
    '<div class="section-title">🔮 Estimación de unidades de la semana siguiente</div>',
    unsafe_allow_html=True,
)

st.write(
    "Ingrese las condiciones comerciales para generar una estimación "
    "de unidades correspondiente a la semana siguiente."
)

st.info(
    "El resultado corresponde a una estimación generada por el modelo predictivo. "
    "No representa una venta futura garantizada."
)

col_pred1, col_pred2, col_pred3 = st.columns(3, gap="large")

with col_pred1:
    producto_pred = st.selectbox(
        "Producto",
        options=productos_disponibles,
        key="producto_pred",
    )

    canal_pred = st.selectbox(
        "Canal",
        options=canales_disponibles,
        key="canal_pred",
    )

with col_pred2:
    visitas_pred = st.number_input(
        "Visitas",
        min_value=0,
        value=121,
        step=1,
    )

    promocion_pred = st.selectbox(
        "Promoción",
        options=[0, 1],
        format_func=lambda valor: "Sí" if valor == 1 else "No",
    )

with col_pred3:
    precio_pred = st.number_input(
        "Precio unitario (u.m.)",
        min_value=0.0,
        value=40.31,
        step=0.01,
        format="%.2f",
    )

    unidades_pred = st.number_input(
        "Unidades observadas",
        min_value=0,
        value=50,
        step=1,
    )

if st.button(
    "Generar estimación",
    type="primary",
    use_container_width=True,
):
    datos_prediccion = pd.DataFrame(
        [
            {
                "producto": producto_pred,
                "canal": canal_pred,
                "visitas": visitas_pred,
                "promocion": promocion_pred,
                "precio_unitario": precio_pred,
                "unidades": unidades_pred,
            }
        ]
    )

    try:
        resultado_prediccion = estimar(modelo, datos_prediccion)
        estimacion = float(resultado_prediccion[0])

        st.session_state["estimacion_generada"] = estimacion
        st.session_state["datos_estimacion"] = datos_prediccion.iloc[0].to_dict()

    except ValueError as error:
        st.error(f"No fue posible generar la estimación: {error}")

    except Exception as error:
        st.error(f"Se produjo un error durante la predicción: {error}")


# =========================================================
# RESULTADO PREDICTIVO
# =========================================================

if "estimacion_generada" in st.session_state:
    estimacion = st.session_state["estimacion_generada"]
    datos_usados = st.session_state["datos_estimacion"]

    st.markdown(
        f"""
        <div class="prediction-card">
            <div class="prediction-title">
                RESULTADO PREDICTIVO — VALOR ESTIMADO, NO OBSERVADO
            </div>
            <div class="prediction-value">
                {estimacion:.2f} unidades
            </div>
            <div style="color:#047857; margin-top:0.5rem; font-weight:650;">
                Estimación para la semana siguiente
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Ver variables utilizadas en la estimación"):
        datos_mostrar = pd.DataFrame(
            {
                "Variable": [
                    "Producto",
                    "Canal",
                    "Visitas",
                    "Promoción",
                    "Precio unitario",
                    "Unidades observadas",
                ],
                "Valor": [
                    datos_usados["producto"],
                    datos_usados["canal"],
                    datos_usados["visitas"],
                    "Sí" if datos_usados["promocion"] == 1 else "No",
                    f'{datos_usados["precio_unitario"]:.2f}',
                    datos_usados["unidades"],
                ],
            }
        )

        st.dataframe(
            datos_mostrar,
            use_container_width=True,
            hide_index=True,
        )

    st.warning(
        "La predicción representa una estimación estadística de unidades para la semana siguiente. "
        "No corresponde a una venta futura garantizada ni debe interpretarse como un resultado comercial real."
    )


# =========================================================
# TABLA DE DATOS
# =========================================================

st.divider()

st.markdown(
    '<div class="section-title">📋 Detalle de registros filtrados</div>',
    unsafe_allow_html=True,
)

st.dataframe(
    df_filtrado,
    use_container_width=True,
    hide_index=True,
)
