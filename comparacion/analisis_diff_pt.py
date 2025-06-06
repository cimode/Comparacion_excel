# comparacion/analisis_diff_pt.py

from modificacion_carga.helpers import get_column_index, get_headers, setup_sheet, apply_table_format
from modificacion_carga.constants import *
from openpyxl import load_workbook
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def procesar_diff_pt(filepath):
    """
    Detecta registros con misma ID entre Equipos y SPlist, pero diferente 'Puesto de trabajo'.
    Los copia a la hoja 'eq diff PT' con información proveniente de la hoja Equipos.
    """
    wb = load_workbook(filepath)

    if SHEET_EQUIPOS not in wb.sheetnames or SHEET_SPLIST not in wb.sheetnames:
        print("❌ Las hojas fuente no existen en el archivo.")
        return 0

    ws_eq = wb[SHEET_EQUIPOS]
    ws_sp = wb[SHEET_SPLIST]
    std_headers = get_headers("standard")
    ws_out = setup_sheet(wb, SHEET_EQ_DIFF_PT, std_headers)

    # Columnas necesarias de Equipos
    c_eq_id = get_column_index(ws_eq, HDR_EQUIPO_ID)
    c_eq_desc = get_column_index(ws_eq, HDR_EQUIPO_NOMBRE)
    c_eq_pob = get_column_index(ws_eq, HDR_EQUIPO_POB)
    c_eq_pt = get_column_index(ws_eq, HDR_EQUIPO_PT)
    c_eq_jz = get_column_index(ws_eq, HDR_EQUIPO_JZ)
    c_eq_estado = get_column_index(ws_eq, HDR_EQUIPO_ESTADO)

    # Columnas necesarias de SPlist
    c_sp_id = get_column_index(ws_sp, HDR_SPLIST_ID)
    c_sp_pt = get_column_index(ws_sp, HDR_SPLIST_PT)

    if 0 in [
            c_eq_id,
            c_eq_desc,
            c_eq_pob,
            c_eq_pt,
            c_eq_jz,
            c_eq_estado,
            c_sp_id,
            c_sp_pt]:
        print("❌ No se encontraron todas las columnas necesarias.")
        return 0

    # Mapear ID -> información completa desde hoja Equipos
    map_equipos = {}
    for row in ws_eq.iter_rows(min_row=2, values_only=True):
        id_val = str(row[c_eq_id - 1]).strip()
        map_equipos[id_val] = {
            'desc': row[c_eq_desc - 1],
            'pob': row[c_eq_pob - 1],
            'pt': str(row[c_eq_pt - 1]).strip(),
            'jz': row[c_eq_jz - 1],
            'estado': row[c_eq_estado - 1]
        }

    # Comparar con hoja SPlist
    diff_pt_count = 0
    for row in ws_sp.iter_rows(min_row=2, values_only=True):
        id_val = str(row[c_sp_id - 1]).strip()
        puesto_sp = str(row[c_sp_pt - 1]).strip()

        if id_val in map_equipos and map_equipos[id_val]['pt'] != puesto_sp:
            # Usar información de la hoja Equipos
            equipo_info = map_equipos[id_val]
            values = [
                id_val,
                equipo_info['desc'],
                equipo_info['pob'],
                equipo_info['pt'],
                equipo_info['jz'],
                equipo_info['estado']
            ]
            ws_out.append(values)
            diff_pt_count += 1

    # Aplicar formato de tabla si hay datos
    if diff_pt_count > 0:
        apply_table_format(ws_out, "EquiposDiffPT")

    wb.save(filepath)
    print(
        f"✅ Diferencias de puesto de trabajo procesadas en hoja '{SHEET_EQ_DIFF_PT}' - {diff_pt_count} registros")
    return diff_pt_count
