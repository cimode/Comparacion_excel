# helpers.py
from openpyxl import load_workbook, Workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
import os
from .constants import *


def setup_sheet(workbook, sheet_name, headers):
    """
    Asegura que exista una hoja con el nombre dado, limpia su contenido y escribe los encabezados.
    :param workbook: instancia de Workbook (openpyxl)
    :param sheet_name: nombre de la hoja
    :param headers: lista de encabezados
    :return: worksheet activa
    """
    if sheet_name in workbook.sheetnames:
        ws = workbook[sheet_name]
    else:
        ws = workbook.create_sheet(title=sheet_name)

    # Limpiar contenidos
    ws.delete_rows(1, ws.max_row)

    # Escribir encabezados en la primera fila
    for col_idx, header in enumerate(headers, start=1):
        ws.cell(row=1, column=col_idx, value=header)

    # Autofit (openpyxl no lo hace automáticamente – opcional)
    # Se puede implementar con ajuste de ancho manual si lo necesitas.

    return ws


def apply_table_format(worksheet, table_name):
    """
    Aplica formato de tabla a una hoja de cálculo.
    :param worksheet: instancia de Worksheet (openpyxl)
    :param table_name: nombre único para la tabla
    """
    # Verificar que hay datos en la hoja
    if worksheet.max_row <= 1:
        return  # No hay datos para formatear como tabla
    
    # Definir el rango de la tabla (desde A1 hasta la última celda con datos)
    min_col = 1
    max_col = worksheet.max_column
    min_row = 1
    max_row = worksheet.max_row
    
    table_range = f"{get_column_letter(min_col)}{min_row}:{get_column_letter(max_col)}{max_row}"
    
    # Crear la tabla
    table = Table(displayName=table_name, ref=table_range)
    
    # Aplicar estilo de tabla
    style = TableStyleInfo(
        name="TableStyleMedium9",  # Estilo azul claro
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False
    )
    table.tableStyleInfo = style
    
    # Agregar la tabla a la hoja
    worksheet.add_table(table)


def get_column_index(ws, header_name):
    """
    Retorna el índice de columna (1-based) si encuentra el encabezado en la fila 1, o 0 si no existe.
    :param ws: hoja de Excel (openpyxl Worksheet)
    :param header_name: nombre del encabezado
    :return: índice de columna o 0
    """
    for cell in ws[1]:
        if str(cell.value).strip().lower() == header_name.strip().lower():
            return cell.column  # 1-based index
    return 0


def get_headers(header_type):
    """
    Retorna un arreglo de encabezados según el tipo.
    :param header_type: "standard", "std" o "vacio"
    :return: lista de strings
    """
    header_type = header_type.lower()
    if header_type in ("standard", "std"):
        header_str = HDR_STD_STR
    elif header_type == "vacio":
        header_str = HDR_VACIO_STR
    else:
        return []

    return header_str.split("|")
