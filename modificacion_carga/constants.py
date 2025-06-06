# constantes.py
# Define constantes globales para nombres de hojas, archivos y encabezados

import os
from dotenv import load_dotenv

# Cargar configuración del archivo .env
load_dotenv()

# Nombres de Hojas
SHEET_SPLIST = "SPlist"
SHEET_EQUIPOS = "Equipos"
SHEET_EQ_NUEVOS = "eq nuevos"
SHEET_EQ_PASIVOS = "eq pasivos"
SHEET_EQ_DIFF_PT = "eq diff PT"
SHEET_DUPLICADOS = "duplicados"
SHEET_VACIO = "Vacio"

# Archivos Externos (Configurables desde .env)
FILE_SPLIST = os.getenv(
    'FILE_SPLIST',
    r"/home/cmc-tech/Documents/equipos_schindler.xlsx")
FILE_EQUIPOS = os.getenv(
    'FILE_EQUIPOS',
    r"/home/cmc-tech/Documents/XOBJ SEMANA ACTUAL.XLSX")

# Configuración de salida
OUTPUT_DIRECTORY = os.getenv('OUTPUT_DIRECTORY', 'output')
KEEP_LAST_N_FILES = int(os.getenv('KEEP_LAST_N_FILES', '10'))

# Encabezados como strings delimitados
HDR_STD_STR = "Título|Descripcion|Poblacion|Puesto de trabajo|Jefe de Zona|Estado Contrato activo-pasivo"
HDR_VACIO_STR = "Título|Descripcion|Poblacion|Puesto de trabajo|Jefe de Zona|Estado Contrato activo-pasivo|Fuente"

# Nombres de Encabezados Clave (Para búsquedas)
# Hoja Equipos (Fuente) - Corregidos según los nombres reales
HDR_EQUIPO_ID = "Equipo"
HDR_EQUIPO_NOMBRE = "Nombre"
HDR_EQUIPO_POB = "Población"
HDR_EQUIPO_PT = "Puesto de trabajo"
HDR_EQUIPO_JZ = "Jefe de Zona"
HDR_EQUIPO_ESTADO = "Estado Contrato (activo/pasivo)"

# Hoja SPlist (Fuente)
HDR_SPLIST_ID = "Título"
HDR_SPLIST_DESC = "Descripcion"
HDR_SPLIST_POB = "Poblacion"
HDR_SPLIST_PT = "Puesto de trabajo"
HDR_SPLIST_JZ = "Jefe de Zona"
HDR_SPLIST_ESTADO = "Estado Contrato activo-pasivo"
