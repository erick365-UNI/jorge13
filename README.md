# AMACHAY – Plataforma de Seguridad Minera 4.0

Aplicación web integral desarrollada con **Streamlit** para la gestión de riesgos en operaciones mineras. Cubre la **Identificación de Peligros y Evaluación de Riesgos (IPERC)**, análisis cualitativo mediante el modelo **Bow-Tie** y generación automatizada de documentos oficiales (**Anexos 9 y 10**) conforme a la normativa peruana.

---

## Características principales

| Módulo | Descripción |
|---|---|
| **Dashboard IPERC** | Carga de reportes Excel/CSV y visualización de matriz de riesgos 5×5 con puntos críticos. |
| **Análisis Bow-Tie** | Generación dinámica de diagramas de barreras preventivas y mitigadoras. |
| **Generador PETS/Estándares** | Formularios para Anexo N° 9 (Estándar) y Anexo N° 10 (PETS) con vista previa del documento. |

---

## Requisitos

- Python 3.9 o superior
- Las librerías listadas en `requirements.txt`

---

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/amachay-seguridad-minera.git
cd amachay-seguridad-minera

# 2. (Opcional) Crear entorno virtual
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install -r requirements.txt
```

---

## Uso

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en `http://localhost:8501`.

---

## Estructura del proyecto

```
amachay-seguridad-minera/
│
├── app.py               # Código principal de la aplicación
├── requirements.txt     # Dependencias de Python
└── README.md            # Este archivo
```

---

## Normativa aplicada

- **D.S. 024-2016-EM** – Reglamento de Seguridad y Salud Ocupacional en Minería (Perú)
- **Anexo N° 9** – Formato de Estándares
- **Anexo N° 10** – Formato de Procedimientos Escritos de Trabajo Seguro (PETS)

---

## Tecnologías utilizadas

- [Streamlit](https://streamlit.io/) – Interfaz web
- [Pandas](https://pandas.pydata.org/) – Análisis de datos
- [Matplotlib](https://matplotlib.org/) – Visualización gráfica
- [NetworkX](https://networkx.org/) – Generación de grafos Bow-Tie
- [OpenPyXL](https://openpyxl.readthedocs.io/) – Lectura de archivos Excel

---

## Licencia

Este proyecto es de uso interno de **AMACHAY**. Para consultas de licenciamiento, contactar al equipo de desarrollo.
