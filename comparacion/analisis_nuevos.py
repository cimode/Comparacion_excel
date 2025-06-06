# comparacion/analisis_nuevos.py

from modificacion_carga.helpers import get_column_index, get_headers, setup_sheet, apply_table_format
from modificacion_carga.constants import *
from openpyxl import load_workbook
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def procesar_equipos_nuevos(filepath):
    """
    Identifica equipos en la hoja 'Equipos' que no estén en 'SPlist'
    y los copia a la hoja 'eq nuevos'.
    """
    wb = load_workbook(filepath)

    if SHEET_EQUIPOS not in wb.sheetnames or SHEET_SPLIST not in wb.sheetnames:
        print("❌ Las hojas fuente no existen en el archivo.")
        return 0

    ws_eq = wb[SHEET_EQUIPOS]
    ws_sp = wb[SHEET_SPLIST]
    std_headers = get_headers("standard")
    ws_out = setup_sheet(wb, SHEET_EQ_NUEVOS, std_headers)

    # Obtener índices de columnas necesarias
    c_eq_id = get_column_index(ws_eq, HDR_EQUIPO_ID)
    c_eq_desc = get_column_index(ws_eq, HDR_EQUIPO_NOMBRE)
    c_eq_pob = get_column_index(ws_eq, HDR_EQUIPO_POB)
    c_eq_pt = get_column_index(ws_eq, HDR_EQUIPO_PT)
    c_eq_jz = get_column_index(ws_eq, HDR_EQUIPO_JZ)
    c_eq_estado = get_column_index(ws_eq, HDR_EQUIPO_ESTADO)
    c_sp_id = get_column_index(ws_sp, HDR_SPLIST_ID)

    if 0 in [
            c_eq_id,
            c_eq_desc,
            c_eq_pob,
            c_eq_pt,
            c_eq_jz,
            c_eq_estado,
            c_sp_id]:
        print("❌ No se encontraron todas las columnas necesarias.")
        return 0

    # Construir set de IDs en SPlist para comparación
    ids_splist = set()
    for row in ws_sp.iter_rows(min_row=2, values_only=True):
        ids_splist.add(str(row[c_sp_id - 1]).strip())

    # Recorrer Equipos y copiar si no existe en SPlist
    equipos_nuevos_count = 0
    for row in ws_eq.iter_rows(min_row=2, values_only=True):
        equipo_id = str(row[c_eq_id - 1]).strip()
        if equipo_id not in ids_splist:
            values = [
                row[c_eq_id - 1],
                row[c_eq_desc - 1],
                row[c_eq_pob - 1],
                row[c_eq_pt - 1],
                row[c_eq_jz - 1],
                row[c_eq_estado - 1]
            ]
            ws_out.append(values)
            equipos_nuevos_count += 1

    # Aplicar formato de tabla si hay datos
    if equipos_nuevos_count > 0:
        apply_table_format(ws_out, "EquiposNuevos")

    wb.save(filepath)
    print(f"✅ Equipos nuevos procesados en hoja '{SHEET_EQ_NUEVOS}' - {equipos_nuevos_count} registros")
    return equipos_nuevos_count
