# comparacion/analisis_pasivos.py

from modificacion_carga.helpers import get_column_index, get_headers, setup_sheet, apply_table_format
from modificacion_carga.constants import *
from openpyxl import load_workbook
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def procesar_equipos_pasivos(filepath):
    """
    Identifica equipos que deben ir a 'eq pasivos':
    1. Equipos que están en SPlist pero NO están en Equipos (dados de baja)
    2. Equipos que están en ambas hojas pero tienen estado 'P' en Equipos
    
    TODOS los equipos en esta hoja tendrán estado 'P' (Pasivo).
    """
    wb = load_workbook(filepath)

    if SHEET_EQUIPOS not in wb.sheetnames or SHEET_SPLIST not in wb.sheetnames:
        print("❌ Las hojas fuente no existen en el archivo.")
        return

    ws_eq = wb[SHEET_EQUIPOS]
    ws_sp = wb[SHEET_SPLIST]
    std_headers = get_headers("standard")
    ws_out = setup_sheet(wb, SHEET_EQ_PASIVOS, std_headers)

    # Columnas necesarias
    c_eq_id = get_column_index(ws_eq, HDR_EQUIPO_ID)
    c_eq_estado = get_column_index(ws_eq, HDR_EQUIPO_ESTADO)
    c_sp_id = get_column_index(ws_sp, HDR_SPLIST_ID)
    c_sp_desc = get_column_index(ws_sp, HDR_SPLIST_DESC)
    c_sp_pob = get_column_index(ws_sp, HDR_SPLIST_POB)
    c_sp_pt = get_column_index(ws_sp, HDR_SPLIST_PT)
    c_sp_jz = get_column_index(ws_sp, HDR_SPLIST_JZ)
    c_sp_estado = get_column_index(ws_sp, HDR_SPLIST_ESTADO)

    if 0 in [
            c_eq_id,
            c_eq_estado,
            c_sp_id,
            c_sp_desc,
            c_sp_pob,
            c_sp_pt,
            c_sp_jz,
            c_sp_estado]:
        print("❌ No se encontraron todas las columnas necesarias.")
        return

    # Crear mapas de equipos
    equipos_en_equipos = {}
    for row in ws_eq.iter_rows(min_row=2, values_only=True):
        if len(row) > max(c_eq_id - 1, c_eq_estado - 1):
            id_val = str(row[c_eq_id - 1]).strip()
            estado_eq = str(row[c_eq_estado - 1]).strip().upper()
            equipos_en_equipos[id_val] = estado_eq

    print(f"📊 Equipos encontrados en hoja Equipos: {len(equipos_en_equipos)}")

    # Contar equipos con estado P
    equipos_p = sum(
        1 for estado in equipos_en_equipos.values() if estado == 'P')
    print(f"📊 Equipos con estado 'P' en Equipos: {equipos_p}")

    # Procesar equipos en SPlist
    equipos_procesados = 0
    for row in ws_sp.iter_rows(min_row=2, values_only=True):
        if len(row) > max(c_sp_id - 1, c_sp_estado - 1):
            id_val = str(row[c_sp_id - 1]).strip()

            # Caso 1: Equipo en SPlist pero NO en Equipos (dado de baja) - Estado: P
            if id_val not in equipos_en_equipos:
                values = [
                    id_val,
                    row[c_sp_desc - 1],
                    row[c_sp_pob - 1],
                    row[c_sp_pt - 1],
                    row[c_sp_jz - 1],
                    "P"  # Todos los equipos pasivos tienen estado 'P'
                ]
                ws_out.append(values)
                equipos_procesados += 1

            # Caso 2: Equipo en ambas hojas pero con estado 'P' en Equipos - Estado: P
            elif equipos_en_equipos[id_val] == 'P':
                values = [
                    id_val,
                    row[c_sp_desc - 1],
                    row[c_sp_pob - 1],
                    row[c_sp_pt - 1],
                    row[c_sp_jz - 1],
                    "P"  # Todos los equipos pasivos tienen estado 'P'
                ]
                ws_out.append(values)
                equipos_procesados += 1

    # Aplicar formato de tabla si hay datos
    if equipos_procesados > 0:
        apply_table_format(ws_out, "EquiposPasivos")

    wb.save(filepath)
    print(
        f"✅ Equipos pasivos procesados en hoja '{SHEET_EQ_PASIVOS}' - {equipos_procesados} registros")
    return equipos_procesados
