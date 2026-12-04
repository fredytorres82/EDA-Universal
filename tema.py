"""
🎨 TEMA VISUAL DEL DASHBOARD
============================
Este es el ÚNICO archivo que necesitas editar para cambiar cómo se ve la app.

Reglas:
  1. Cambia solo lo que está a la DERECHA del signo "=".
  2. Los colores van entre comillas y en formato hexadecimal: "#1d4ed8".
     Busca colores en: https://htmlcolorcodes.com/es/
  3. No borres ningún nombre de la izquierda (la app los necesita).
  4. Guarda el archivo (Ctrl + S) y recarga la página del dashboard.

Si algo se daña, vuelve a copiar este archivo desde GitHub.
"""

# ---------------------------------------------------------------------------
# 1. TEXTOS DE LA APP
# ---------------------------------------------------------------------------
TITULO = "Mi análisis de ventas"
ICONO = "🛒"
SUBTITULO = (
    "Carga un archivo, diagnostica su calidad, límpialo paso a paso viendo el código "
    "pandas de cada acción y explóralo con filtros, tablas dinámicas y gráficos interactivos."
)
PIE_DE_PAGINA = "Mi análisis de ventas · Streamlit + pandas + Plotly"

# ---------------------------------------------------------------------------
# 2. TIPOGRAFÍA
# ---------------------------------------------------------------------------
FUENTE = "Poppins"
TAMANO_TEXTO_GRAFICOS = 13

# ---------------------------------------------------------------------------
# 3. COLORES GENERALES
# ---------------------------------------------------------------------------
MODO_OSCURO = True

COLOR_FONDO = "#111827"
COLOR_TARJETAS = "#1F2937"
COLOR_BORDES = "#374151"
COLOR_TEXTO = "#E5E7EB"
COLOR_TITULOS = "#F9FAFB"
COLOR_TEXTO_SECUNDARIO = "#9CA3AF"
COLOR_PRINCIPAL = "#60A5FA"

# ---------------------------------------------------------------------------
# 4. ENCABEZADO (el banner grande de arriba)
# ---------------------------------------------------------------------------
ENCABEZADO_COLOR_1 = "#172554"
ENCABEZADO_COLOR_2 = "#1E40AF"
ENCABEZADO_COLOR_3 = "#2563EB"
ENCABEZADO_COLOR_TEXTO = "#F9FAFB"

# ---------------------------------------------------------------------------
# 5. FORMA
# ---------------------------------------------------------------------------
REDONDEO = 16
SOMBRAS = True

# ---------------------------------------------------------------------------
# 6. COLORES DE LOS GRÁFICOS
# ---------------------------------------------------------------------------
PALETA = [
    "#60A5FA",
    "#22D3EE",
    "#A78BFA",
    "#F472B6",
    "#FBBF24",
    "#34D399",
    "#FB7185",
    "#D1D5DB"
]

SECUENCIAL = ["#DBEAFE", "#BFDBFE", "#93C5FD", "#60A5FA", "#3B82F6", "#2563EB", "#1E3A8A"]

DIVERGENTE = ["#EF4444", "#FCA5A5", "#374151", "#93C5FD", "#2563EB"]
