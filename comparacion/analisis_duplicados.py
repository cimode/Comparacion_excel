# comparacion/analisis_duplicados.py

from modificacion_carga.helpers import get_column_index, get_headers, setup_sheet, apply_table_format
from modificacion_carga.constants import *
from collections import defaultdict
from openpyxl import load_workbook
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def procesar_duplicados(filepath):
    """
    Detecta registros duplicados en 'SPlist' según su ID (Título)
    y los copia a la hoja 'duplicados'.
    """
    wb = load_workbook(filepath)

    if SHEET_SPLIST not in wb.sheetnames:
        print("❌ La hoja SPlist no existe.")
        return

    ws_sp = wb[SHEET_SPLIST]
    std_headers = get_headers("standard")
    ws_out = setup_sheet(wb, SHEET_DUPLICADOS, std_headers)

    c_sp_id = get_column_index(ws_sp, HDR_SPLIST_ID)
    c_sp_desc = get_column_index(ws_sp, HDR_SPLIST_DESC)
    c_sp_pob = get_column_index(ws_sp, HDR_SPLIST_POB)
    c_sp_pt = get_column_index(ws_sp, HDR_SPLIST_PT)
    c_sp_jz = get_column_index(ws_sp, HDR_SPLIST_JZ)
    c_sp_estado = get_column_index(ws_sp, HDR_SPLIST_ESTADO)

    if 0 in [c_sp_id, c_sp_desc, c_sp_pob, c_sp_pt, c_sp_jz, c_sp_estado]:
        print("❌ No se encontraron todas las columnas necesarias.")
        print(
            f"Índices obtenidos: ID={c_sp_id}, DESC={c_sp_desc}, POB={c_sp_pob}, PT={c_sp_pt}, JZ={c_sp_jz}, ESTADO={c_sp_estado}")
        return

    seen = defaultdict(int)
    rows_by_id = defaultdict(list)

    # Contar duplicados y almacenar filas completas
    for row in ws_sp.iter_rows(min_row=2, values_only=True):
        if row[c_sp_id - 1] is not None:  # Verificar que el ID no sea None
            key = str(row[c_sp_id - 1]).strip()
            seen[key] += 1
            rows_by_id[key].append(row)

    # Escribir duplicados
    duplicados_encontrados = 0
    for key, count in seen.items():
        if count > 1:
            for row in rows_by_id[key]:
                values = [
                    row[c_sp_id - 1],
                    row[c_sp_desc - 1],
                    row[c_sp_pob - 1],
                    row[c_sp_pt - 1],
                    row[c_sp_jz - 1],
                    row[c_sp_estado - 1]
                ]
                ws_out.append(values)
                duplicados_encontrados += 1

    # Aplicar formato de tabla si hay datos
    if duplicados_encontrados > 0:
        apply_table_format(ws_out, "EquiposDuplicados")

    wb.save(filepath)
    print(
        f"✅ Duplicados escritos en hoja '{SHEET_DUPLICADOS}' - {duplicados_encontrados} registros")
    return duplicados_encontrados
