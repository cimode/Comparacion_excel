# comparacion/analisis_vacio.py

from modificacion_carga.helpers import get_column_index, get_headers, setup_sheet, apply_table_format
from modificacion_carga.constants import *
from openpyxl import load_workbook
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def procesar_equipos_vacios(filepath):
    """
    Identifica equipos con campos vacíos o incompletos tanto en 'Equipos' como en 'SPlist'
    y los copia a la hoja 'Vacio'.
    """
    wb = load_workbook(filepath)

    if SHEET_EQUIPOS not in wb.sheetnames or SHEET_SPLIST not in wb.sheetnames:
        print("❌ Las hojas fuente no existen en el archivo.")
        return 0

    ws_eq = wb[SHEET_EQUIPOS]
    ws_sp = wb[SHEET_SPLIST]
    vacio_headers = get_headers("vacio")
    ws_out = setup_sheet(wb, SHEET_VACIO, vacio_headers)

    # Columnas necesarias de Equipos
    c_eq_id = get_column_index(ws_eq, HDR_EQUIPO_ID)
    c_eq_desc = get_column_index(ws_eq, HDR_EQUIPO_NOMBRE)
    c_eq_pob = get_column_index(ws_eq, HDR_EQUIPO_POB)
    c_eq_pt = get_column_index(ws_eq, HDR_EQUIPO_PT)
    c_eq_jz = get_column_index(ws_eq, HDR_EQUIPO_JZ)
    c_eq_estado = get_column_index(ws_eq, HDR_EQUIPO_ESTADO)

    # Columnas necesarias de SPlist
    c_sp_id = get_column_index(ws_sp, HDR_SPLIST_ID)
    c_sp_desc = get_column_index(ws_sp, HDR_SPLIST_DESC)
    c_sp_pob = get_column_index(ws_sp, HDR_SPLIST_POB)
    c_sp_pt = get_column_index(ws_sp, HDR_SPLIST_PT)
    c_sp_jz = get_column_index(ws_sp, HDR_SPLIST_JZ)
    c_sp_estado = get_column_index(ws_sp, HDR_SPLIST_ESTADO)

    if 0 in [c_eq_id, c_eq_desc, c_eq_pob, c_eq_pt, c_eq_jz, c_eq_estado,
             c_sp_id, c_sp_desc, c_sp_pob, c_sp_pt, c_sp_jz, c_sp_estado]:
        print("❌ No se encontraron todas las columnas necesarias.")
        return 0

    equipos_vacios_count = 0

    def es_campo_vacio(valor):
        """Determina si un campo está vacío o es inválido"""
        if valor is None:
            return True
        valor_str = str(valor).strip()
        return valor_str == "" or valor_str.lower() in ['none', 'null', 'n/a', '#n/a']

    # Procesar hoja Equipos
    for row in ws_eq.iter_rows(min_row=2, values_only=True):
        if len(row) <= max(c_eq_id - 1, c_eq_desc - 1, c_eq_pob - 1, c_eq_pt - 1, c_eq_jz - 1, c_eq_estado - 1):
            continue

        campos_vacios = []
        
        # Verificar cada campo
        if es_campo_vacio(row[c_eq_id - 1]):
            campos_vacios.append("ID")
        if es_campo_vacio(row[c_eq_desc - 1]):
            campos_vacios.append("Descripción")
        if es_campo_vacio(row[c_eq_pob - 1]):
            campos_vacios.append("Población")
        if es_campo_vacio(row[c_eq_pt - 1]):
            campos_vacios.append("Puesto de trabajo")
        if es_campo_vacio(row[c_eq_jz - 1]):
            campos_vacios.append("Jefe de Zona")
        if es_campo_vacio(row[c_eq_estado - 1]):
            campos_vacios.append("Estado")

        # Si hay campos vacíos, agregar a la hoja Vacio
        if campos_vacios:
            values = [
                row[c_eq_id - 1] if not es_campo_vacio(row[c_eq_id - 1]) else "VACÍO",
                row[c_eq_desc - 1] if not es_campo_vacio(row[c_eq_desc - 1]) else "VACÍO",
                row[c_eq_pob - 1] if not es_campo_vacio(row[c_eq_pob - 1]) else "VACÍO",
                row[c_eq_pt - 1] if not es_campo_vacio(row[c_eq_pt - 1]) else "VACÍO",
                row[c_eq_jz - 1] if not es_campo_vacio(row[c_eq_jz - 1]) else "VACÍO",
                row[c_eq_estado - 1] if not es_campo_vacio(row[c_eq_estado - 1]) else "VACÍO",
                f"Equipos (campos vacíos: {', '.join(campos_vacios)})"
            ]
            ws_out.append(values)
            equipos_vacios_count += 1

    # Procesar hoja SPlist
    for row in ws_sp.iter_rows(min_row=2, values_only=True):
        if len(row) <= max(c_sp_id - 1, c_sp_desc - 1, c_sp_pob - 1, c_sp_pt - 1, c_sp_jz - 1, c_sp_estado - 1):
            continue

        campos_vacios = []
        
        # Verificar cada campo
        if es_campo_vacio(row[c_sp_id - 1]):
            campos_vacios.append("ID")
        if es_campo_vacio(row[c_sp_desc - 1]):
            campos_vacios.append("Descripción")
        if es_campo_vacio(row[c_sp_pob - 1]):
            campos_vacios.append("Población")
        if es_campo_vacio(row[c_sp_pt - 1]):
            campos_vacios.append("Puesto de trabajo")
        if es_campo_vacio(row[c_sp_jz - 1]):
            campos_vacios.append("Jefe de Zona")
        if es_campo_vacio(row[c_sp_estado - 1]):
            campos_vacios.append("Estado")

        # Si hay campos vacíos, agregar a la hoja Vacio
        if campos_vacios:
            values = [
                row[c_sp_id - 1] if not es_campo_vacio(row[c_sp_id - 1]) else "VACÍO",
                row[c_sp_desc - 1] if not es_campo_vacio(row[c_sp_desc - 1]) else "VACÍO",
                row[c_sp_pob - 1] if not es_campo_vacio(row[c_sp_pob - 1]) else "VACÍO",
                row[c_sp_pt - 1] if not es_campo_vacio(row[c_sp_pt - 1]) else "VACÍO",
                row[c_sp_jz - 1] if not es_campo_vacio(row[c_sp_jz - 1]) else "VACÍO",
                row[c_sp_estado - 1] if not es_campo_vacio(row[c_sp_estado - 1]) else "VACÍO",
                f"SPlist (campos vacíos: {', '.join(campos_vacios)})"
            ]
            ws_out.append(values)
            equipos_vacios_count += 1

    # Aplicar formato de tabla si hay datos
    if equipos_vacios_count > 0:
        apply_table_format(ws_out, "EquiposVacios")

    wb.save(filepath)
    print(f"✅ Equipos con campos vacíos procesados en hoja '{SHEET_VACIO}' - {equipos_vacios_count} registros")
    return equipos_vacios_count 