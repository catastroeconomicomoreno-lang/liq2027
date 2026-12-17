import os
import streamlit as st

# ==============================================================================
# CONFIGURACIÓN DE PARÁMETROS - EJERCICIO 2027
# ==============================================================================

TITULO_APP = "LIQUIDADOR TASAS POR SERVICIOS GENERALES - MUNICIPIO DE MORENO"

VALOR_UVIS = 1700.0
UVIS_TERRENO = 5.0
UVIS_CUBIERTA = 50.0
UVIS_SEMICUBIERTA = 25.0

# Tabla Base Imponible: (Limite Superior, Limite Inferior, Cuota Fija, Alicuota Excedente)
TABLA_BASE_IMPONIBLE = [
    (7146000.00, 0.0, 148051.20, 0.0),
    (8042625.00, 7146000.00, 148051.20, 0.0150),
    (9114974.74, 8042625.00, 203171.36, 0.0152),
    (10187324.70, 9114974.74, 278814.90, 0.0153),
    (16085249.53, 10187324.70, 382621.60, 0.0156),
    (21982249.53, 16085249.53, 525076.97, 0.0160),
    (30775149.34, 21982249.53, 1037924.53, 0.0164),
    (39568049.16, 30775149.34, 2051675.05, 0.0169),
    (48360948.88, 39568049.16, 2749244.56, 0.0170),
    (158031561.89, 48360948.88, 5434457.24, 0.0171),
    (1027205152.29, 158031561.89, 7282172.70, 0.0173),
    (float("inf"), 1027205152.29, 43987717.78, 0.0183),
]
# ==============================================================================

st.set_page_config(
    page_title=TITULO_APP,
    layout="wide",
)

ruta_base = os.path.dirname(__file__)
ruta_encabezado = os.path.join(ruta_base, "encabezado.png")

if os.path.exists(ruta_encabezado):
    st.image(ruta_encabezado, use_container_width=True)

st.markdown(
    """
    <style>
        .stApp, html, body, [data-testid="stAppViewContainer"],
        label, p, span, div, [data-testid="stWidgetLabel"] p, .stMarkdown p {
            font-family: Arial, sans-serif !important;
            color: #1e293b !important;
            font-size: 13px !important;
        }
        
        div[data-testid="stMarkdownContainer"] p, .stRadio label {
            font-family: Arial, sans-serif !important;
            color: #1e293b !important;
            font-size: 13px !important;
        }
        
        [data-testid="stWidgetLabel"] {
            margin-bottom: 2px !important;
            padding-bottom: 0px !important;
        }
        
        div.row-widget.stRadio > div {
            flex-direction: row !important;
            gap: 10px !important;
        }
        
        .resultado-box {
            background-color: #ffffff !important;
            padding: 6px 10px;
            border-radius: 4px;
            border: 1px solid #cbd5e1 !important;
            margin-bottom: 4px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04);
        }
        
        .resultado-label {
            font-family: Arial, sans-serif !important;
            color: #1e293b !important;
            font-weight: bold;
            font-size: 13px !important;
        }
        
        .resultado-valor {
            font-family: Arial, sans-serif !important;
            color: #1e293b !important;
            font-weight: bold;
            font-size: 13px !important;
        }
        
        .stButton>button {
            background-color: #0284c7 !important;
            color: white !important;
            font-weight: bold !important;
            border-radius: 4px !important;
            border: none !important;
            padding: 8px 16px !important;
            width: 100% !important;
            font-size: 13px !important;
        }

        @media print {
            body, .stApp, [data-testid="stAppViewContainer"] {
                background-color: #ffffff !important;
                color: #000000 !important;
                font-size: 10pt !important;
            }
            header, [data-testid="stSidebar"], [data-testid="stHeader"], .stDeployButton, [data-testid="stDecoration"] {
                display: none !important;
            }
            .stButton {
                display: none !important;
            }
            [data-testid="stAppViewContainer"] {
                overflow: visible !important;
                position: static !important;
            }
            .block-container {
                padding-top: 0 !important;
                padding-bottom: 0 !important;
                max-width: 100% !important;
            }
            .resultado-box {
                border: 1px solid #000000 !important;
                page-break-inside: avoid !important;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<br>", unsafe_allow_html=True)

col_p1, col_p2, col_p3 = st.columns(3)
with col_p2:
    entry_partida = st.text_input("PARTIDA MUNICIPAL N°:")

st.markdown("---")

col_f1_1, col_f1_2, col_f1_3, col_f1_4 = st.columns(4)
with col_f1_1:
    var_estado = st.radio("Estado:", ["EDIFICADO", "BALDIO"])
with col_f1_2:
    var_uso = st.radio("Uso:", ["RESIDENCIAL", "COMERCIAL", "INDUSTRIAL"])
with col_f1_3:
    var_acceso = st.radio("Acceso Principal:", ["NO", "SI"])
with col_f1_4:
    var_zonif = st.selectbox("Zonificación:", ["A/B", "F", "OTRA"])

st.markdown("---")

st.markdown(
    "<p style='font-weight: bold; margin-bottom: 2px;'>DESCUENTOS:</p>",
    unsafe_allow_html=True,
)
col_desc1, col_desc2, col_desc3, col_desc4 = st.columns(4)
with col_desc1:
    var_bc = st.radio("Buen Contribuyente (BC 10%):", ["NO", "SI"], horizontal=True)
with col_desc2:
    var_da = st.radio("Débito Automático (DA 10%):", ["NO", "SI"], horizontal=True)
with col_desc3:
    var_be = st.radio("Boleta Electrónica (BE 5%):", ["NO", "SI"], horizontal=True)
with col_desc4:
    entry_edenor = st.text_input("EDENOR ($):", "0,00")

st.markdown("---")

col_tope1, col_tope2, col_tope3 = st.columns(3)
with col_tope1:
    var_tope = st.radio("Liberar Tope:", ["NO", "SI"], horizontal=True)
with col_tope2:
    var_prototipico = st.radio("Valuación Prototípica:", ["NO", "SI"], horizontal=True)

st.markdown("---")

col_sup1, col_sup2, col_sup3, col_val1, col_val2 = st.columns(5)
with col_sup1:
    entry_sup_terreno = st.text_input("Superficie Terreno (m²):", "")
with col_sup2:
    entry_sup_edificada = st.text_input("Superficie Cubierta (m²):", "")
with col_sup3:
    entry_sup_semicub = st.text_input("Superficie Semicubierta (m²):", "")

try:
    sup_terreno_pre = (
        float(entry_sup_terreno.replace(".", "").replace(",", "."))
        if entry_sup_terreno
        else 0.0
    )
    sup_edificada_pre = (
        float(entry_sup_edificada.replace(".", "").replace(",", "."))
        if entry_sup_edificada
        else 0.0
    )
    sup_semicub_pre = (
        float(entry_sup_semicub.replace(".", "").replace(",", "."))
        if entry_sup_semicub
        else 0.0
    )
except ValueError:
    sup_terreno_pre = 0.0
    sup_edificada_pre = 0.0
    sup_semicub_pre = 0.0

# Cálculo prototípico en UVIS ($1.700)
val_terreno_proto = sup_terreno_pre * UVIS_TERRENO * VALOR_UVIS
val_edificada_proto = sup_edificada_pre * UVIS_CUBIERTA * VALOR_UVIS
val_semicub_proto = sup_semicub_pre * UVIS_SEMICUBIERTA * VALOR_UVIS
valuacion_prototipica_calc = round(
    val_terreno_proto + val_edificada_proto + val_semicub_proto, 2
)

valuacion_calc_str = (
    f"{valuacion_prototipica_calc:,.2f}".replace(",", "X")
    .replace(".", ",")
    .replace("X", ".")
)

default_val_valuacion = valuacion_calc_str if var_prototipico == "SI" else ""

with col_val1:
    entry_va = st.text_input("Valuación ($):", value=default_val_valuacion)
with col_val2:
    var_anio = st.selectbox(
        "Valuación año:",
        ["2023 o anterior", "2024", "2025", "2026", "2027"],
    )

try:
    sup_terreno = sup_terreno_pre
    sup_edificada = sup_edificada_pre
    sup_semicub = sup_semicub_pre

    hay_datos = (
        (sup_terreno > 0)
        or (sup_edificada > 0)
        or (sup_semicub > 0)
        or bool(entry_va.strip())
    )

    if not hay_datos:
        bi = 0.0
        ca = 1.0
        cu = 1.0
        cb = 1.0
        cap = 1.0
        lim_inf = 0.0
        cfa_val = 0.0
        alic = 0.0
        tasa_anual = 0.0
        tasa_mensual = 0.0
        tasa_proteccion = 0.0
        tasa_salud = 0.0
        monto_bc = 0.0
        monto_da = 0.0
        monto_be = 0.0
        monto_edenor = 0.0
        tasa_total = 0.0
    else:
        if var_prototipico == "SI":
            va = valuacion_prototipica_calc
        else:
            va = (
                float(entry_va.replace(".", "").replace(",", "."))
                if entry_va
                else 0.0
            )

        estado_sel = var_estado
        uso_sel = var_uso
        anio_sel = var_anio

        # Coeficiente por año (CA)
        if anio_sel == "2023 o anterior":
            ca = 23.82
        elif anio_sel == "2024":
            ca = 3.44
        elif anio_sel == "2025":
            ca = 1.70
        elif anio_sel == "2026":
            ca = 1.37
        else:
            ca = 1.00

        # Coeficiente por uso (CU)
        if uso_sel == "RESIDENCIAL":
            cu = 1.0
        elif uso_sel == "COMERCIAL":
            cu = 1.1
        else:
            cu = 1.25

        # Coeficiente de baldío (CB)
        if estado_sel == "EDIFICADO":
            cb = 1.0
        else:
            if sup_terreno <= 500:
                cb = 1.6
            elif sup_terreno <= 5000:
                cb = 1.7
            else:
                cb = 2.0

        # Coeficiente según ubicación acceso principal (CAP)
        if var_acceso == "SI":
            if estado_sel == "BALDIO":
                cap = 1.6
            elif uso_sel == "RESIDENCIAL":
                cap = 1.2
            else:
                cap = 1.5
        else:
            cap = 1.0

        bi = round(va * ca * cu * cb * cap, 2)

        lim_inf, cfa_val, alic = 0.0, 0.0, 0.0
        for limite_sup, l_inf, cfa, alic_val in TABLA_BASE_IMPONIBLE:
            if bi <= limite_sup:
                lim_inf = l_inf
                cfa_val = cfa
                alic = alic_val
                break

        excedente = max(0.0, bi - lim_inf)
        tasa_anual = round(((excedente * alic) + cfa_val), 2)
        tasa_mensual = round(tasa_anual / 12, 2)

        # 1. Descuentos en cascada sobre la tasa mensual
        monto_bc = round(tasa_mensual * 0.10, 2) if var_bc == "SI" else 0.0
        base_da = tasa_mensual - monto_bc
        monto_da = round(base_da * 0.10, 2) if var_da == "SI" else 0.0
        base_be = base_da - monto_da
        monto_be = round(base_be * 0.05, 2) if var_be == "SI" else 0.0

        subtotal_con_desc = tasa_mensual - monto_bc - monto_da - monto_be

        # 2. Sobretasas sobre el subtotal ya descontado
        tasa_proteccion = round(subtotal_con_desc * 0.095, 2)
        tasa_salud = round(subtotal_con_desc * 0.105, 2)

        monto_edenor = (
            float(entry_edenor.replace(".", "").replace(",", "."))
            if entry_edenor
            else 0.0
        )

        # 3. Total final restando EDENOR
        tasa_total = round(
            subtotal_con_desc + tasa_proteccion + tasa_salud - monto_edenor, 2
        )

        if var_tope == "NO" and tasa_total < 4500.0:
            tasa_total = 8900.0 if estado_sel == "BALDIO" else 4500.0

    def fmt(val):
        return (
            f"${val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )

    bi_str = fmt(bi)
    lim_str = fmt(lim_inf)
    cfa_str = fmt(cfa_val)
    tasa_anual_str = fmt(tasa_anual)
    alic_str = f"{alic * 100:.2f}%"
    tasa_mensual_str = fmt(tasa_mensual)
    bc_str = f"-{fmt(monto_bc)}" if monto_bc > 0 else f"-{fmt(0.0)}"
    da_str = f"-{fmt(monto_da)}" if monto_da > 0 else f"-{fmt(0.0)}"
    be_str = f"-{fmt(monto_be)}" if monto_be > 0 else f"-{fmt(0.0)}"
    edenor_str = f"-{fmt(monto_edenor)}" if monto_edenor > 0 else f"-{fmt(0.0)}"
    tasa_prot_str = fmt(tasa_proteccion)
    tasa_salud_str = fmt(tasa_salud)
    tasa_total_str = fmt(tasa_total)

    st.markdown("---")
    st.markdown(
        "<p style='font-family: Arial, sans-serif; font-size: 13px; font-weight:"
        " bold; text-transform: uppercase; margin-bottom: 8px;'>BASE IMPONIBLE"
        " Y COEFICIENTES</p>",
        unsafe_allow_html=True,
    )

    c_bi, c_ca, c_cu, c_cb, c_cap = st.columns(5)
    with c_bi:
        st.markdown(
            f'<div class="resultado-box"><span class="resultado-label">BI:</span><span class="resultado-valor">{bi_str}</span></div>',
            unsafe_allow_html=True,
        )
    with c_ca:
        st.markdown(
            f'<div class="resultado-box"><span class="resultado-label">CA:</span><span class="resultado-valor">{ca}</span></div>',
            unsafe_allow_html=True,
        )
    with c_cu:
        st.markdown(
            f'<div class="resultado-box"><span class="resultado-label">CU:</span><span class="resultado-valor">{cu}</span></div>',
            unsafe_allow_html=True,
        )
    with c_cb:
        st.markdown(
            f'<div class="resultado-box"><span class="resultado-label">CB:</span><span class="resultado-valor">{cb}</span></div>',
            unsafe_allow_html=True,
        )
    with c_cap:
        st.markdown(
            f'<div class="resultado-box"><span class="resultado-label">CAP:</span><span class="resultado-valor">{cap}</span></div>',
            unsafe_allow_html=True,
        )

    def caja_horizontal(descripcion, valor_texto, columna_destino):
        with columna_destino:
            st.markdown(
                f"""
                <div class="resultado-box">
                    <span class="resultado-label">{descripcion}</span>
                    <span class="resultado-valor">{valor_texto}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    f1_c1, f1_c2, f1_c3 = st.columns(3)
    caja_horizontal("Límite inferior:", lim_str, f1_c1)
    caja_horizontal("Alícuota:", alic_str, f1_c2)
    caja_horizontal("CFA:", cfa_str, f1_c3)

    f2_c1, f2_c2, f2_c3 = st.columns(3)
    caja_horizontal("TSG Anual:", tasa_anual_str, f2_c1)
    caja_horizontal("TSG Mensual:", tasa_mensual_str, f2_c2)

    f3_c1, f3_c2, f3_c3 = st.columns(3)
    caja_horizontal("Tasa de Salud:", tasa_salud_str, f3_c1)
    caja_horizontal("Tasa de Protección:", tasa_prot_str, f3_c2)
    caja_horizontal("EDENOR:", edenor_str, f3_c3)

    f4_c1, f4_c2, f4_c3 = st.columns(3)
    caja_horizontal("BC:", bc_str, f4_c1)
    caja_horizontal("DA:", da_str, f4_c2)
    caja_horizontal("BE:", be_str, f4_c3)

    st.markdown(
        f"""
        <div class="resultado-box" style="border: 2px solid #1e293b !important; margin-top: 10px; padding: 10px 14px;">
            <span class="resultado-label" style="font-size: 13px; font-weight: bold;">TSG Total:</span>
            <span class="resultado-valor" style="font-size: 13px; font-weight: bold;">{tasa_total_str}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🖨️ IMPRIMIR REPORTE EN HOJA A4"):
        st.markdown("""<script>window.print();</script>""", unsafe_allow_html=True)
        st.success("Abriendo ventana de impresión...")

    ruta_pie = os.path.join(ruta_base, "pie_pagina.png")
    if os.path.exists(ruta_pie):
        st.markdown("<br>", unsafe_allow_html=True)
        st.image(ruta_pie, use_container_width=True)

except ValueError:
    st.error("Revise que los campos numéricos sean válidos.")
```[cite: 4]

Si necesitás agregar algún tope mínimo distinto para este ejercicio o modificar porcentajes de descuento/cuotas, avisame y lo sumamos.