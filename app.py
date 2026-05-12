import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

# Configuración de página
st.set_page_config(page_title="AMACHAY - Seguridad Minera", layout="wide")

# Estilos personalizados (Azul corporativo y Dorado)
st.markdown("""
    <style>
    .main { background-color: #050E17; color: #E8EDF2; }
    .stButton>button { background-color: #C5A059; color: #050E17; font-weight: bold; }
    .css-1d391kg { background-color: #0A1C2F; }
    </style>
    """, unsafe_allow_html=True)


def main():
    # Sidebar - logo opcional (comentado si no se tiene la imagen)
    # st.sidebar.image("logo.png", width=150)

    menu = ["Inicio", "Dashboard IPERC", "Análisis Bow-Tie", "Generador PETS/Estándar"]
    choice = st.sidebar.selectbox("Navegación", menu)

    # ── INICIO ──────────────────────────────────────────────────────────────
    if choice == "Inicio":
        st.title("AMACHAY: Seguridad Minera")
        st.subheader("Plataforma de Gestión de Riesgos y Automatización")
        st.write(
            "Bienvenido al sistema integral de identificación de peligros "
            "y gestión documental."
        )
        st.info(
            "Utilice el menú lateral para navegar entre los módulos: "
            "IPERC, Bow-Tie y Generador de Documentos."
        )

    # ── DASHBOARD IPERC ─────────────────────────────────────────────────────
    elif choice == "Dashboard IPERC":
        st.header("Identificación de Peligros y Evaluación de Riesgos (IPERC)")
        uploaded_file = st.file_uploader(
            "Subir reporte diario (Excel/CSV)", type=["xlsx", "csv"]
        )

        if uploaded_file:
            try:
                if uploaded_file.name.endswith(".csv"):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)

                st.success("Archivo cargado correctamente.")
                st.dataframe(df)
            except Exception as e:
                st.error(f"Error al leer el archivo: {e}")
        else:
            # Tabla de ejemplo cuando no hay archivo cargado
            st.info("Mostrando datos de ejemplo. Suba un archivo para analizar sus datos.")
            df_iperc = pd.DataFrame({
                "Área": ["Galería Sur", "Taller Mecánico", "Nivel 4000", "Polvorín"],
                "Peligro": [
                    "Desprendimiento de roca",
                    "Derrame de combustible",
                    "Gases tóxicos",
                    "Explosivos sin control",
                ],
                "Probabilidad": ["Alta", "Media", "Alta", "Baja"],
                "Consecuencia": ["Grave", "Moderada", "Grave", "Catastrófica"],
                "Nivel de Riesgo": ["Alto", "Medio", "Alto", "Crítico"],
            })
            st.table(df_iperc)

    # ── ANÁLISIS BOW-TIE ────────────────────────────────────────────────────
    elif choice == "Análisis Bow-Tie":
        st.header("Generador de Diagrama Bow-Tie")

        top_event = st.text_input(
            "Evento Crítico (Top Event)", "Incendio en Scoop"
        )

        col1, col2 = st.columns(2)
        with col1:
            cause = st.text_input("Amenaza / Causa", "Fuga de combustible")
            prev = st.text_input("Barrera Preventiva", "Revisión pre-operacional")
        with col2:
            cons = st.text_input("Consecuencia", "Quemaduras al operador")
            mitig = st.text_input("Barrera Mitigadora", "Extintor en equipo")

        if st.button("Generar Diagrama Bow-Tie"):
            if not all([cause, prev, cons, mitig, top_event]):
                st.warning("Complete todos los campos antes de generar el diagrama.")
            else:
                fig, ax = plt.subplots(figsize=(12, 5))
                fig.patch.set_facecolor("#050E17")
                ax.set_facecolor("#050E17")
                ax.set_xlim(0, 10)
                ax.set_ylim(0, 5)
                ax.axis("off")

                # Nodo central
                ax.annotate(
                    top_event,
                    xy=(5, 2.5), fontsize=10, ha="center", va="center",
                    color="#050E17", fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.5", fc="#C5A059", ec="#E8EDF2", lw=2),
                )
                # Causa (izquierda)
                ax.annotate(
                    cause,
                    xy=(1.5, 4), fontsize=9, ha="center", va="center",
                    color="#E8EDF2",
                    bbox=dict(boxstyle="round,pad=0.4", fc="#0A3060", ec="#C5A059", lw=1.5),
                )
                ax.annotate(
                    "", xy=(4.2, 2.7), xytext=(2.4, 3.8),
                    arrowprops=dict(arrowstyle="->", color="#C5A059", lw=1.5),
                )
                # Barrera preventiva
                ax.annotate(
                    f"[{prev}]",
                    xy=(3, 3.3), fontsize=8, ha="center", va="center",
                    color="#C5A059", style="italic",
                )
                # Consecuencia (derecha)
                ax.annotate(
                    cons,
                    xy=(8.5, 4), fontsize=9, ha="center", va="center",
                    color="#E8EDF2",
                    bbox=dict(boxstyle="round,pad=0.4", fc="#5C0A0A", ec="#C5A059", lw=1.5),
                )
                ax.annotate(
                    "", xy=(7.6, 3.8), xytext=(5.8, 2.7),
                    arrowprops=dict(arrowstyle="->", color="#C5A059", lw=1.5),
                )
                # Barrera mitigadora
                ax.annotate(
                    f"[{mitig}]",
                    xy=(7, 3.3), fontsize=8, ha="center", va="center",
                    color="#C5A059", style="italic",
                )

                ax.set_title(
                    "Diagrama Bow-Tie - AMACHAY Seguridad Minera",
                    color="#E8EDF2", fontsize=12, pad=12,
                )
                st.pyplot(fig)
                plt.close(fig)

    # ── GENERADOR PETS / ESTÁNDAR ────────────────────────────────────────────
    elif choice == "Generador PETS/Estándar":
        st.header("Gestión Documental (Anexo 9 y 10)")

        doc_type = st.radio(
            "Seleccione Formato",
            ["Anexo N° 9: Estándar", "Anexo N° 10: PETS"],
        )
        unidad = st.text_input("Unidad Minera")
        codigo = st.text_input("Código de Documento")
        contenido = st.text_area(
            "Contenido del Procedimiento / Especificaciones", height=200
        )

        if st.button("Vista Previa del Documento"):
            if not unidad or not codigo:
                st.warning("Complete los campos Unidad Minera y Código de Documento.")
            else:
                st.markdown("---")
                st.markdown(f"### {doc_type}")
                st.markdown(f"**Unidad Minera:** {unidad}  |  **Código:** {codigo}")
                st.markdown("**Contenido:**")
                st.write(contenido if contenido else "_Sin contenido ingresado._")
                st.markdown("---")
                st.info(
                    "Para exportar a PDF integre la librería `reportlab` o `fpdf2` "
                    "y agregue la función de generación de PDF."
                )


if __name__ == "__main__":
    main()
