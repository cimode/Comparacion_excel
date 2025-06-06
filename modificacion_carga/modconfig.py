# modconfig.py
from openpyxl import load_workbook, Workbook
from .constants import *
from .helpers import setup_sheet, get_headers
import os


def configurar_hojas(filepath):
    """
    Crea o abre un archivo Excel y configura las hojas necesarias con encabezados.
    """
    if os.path.exists(filepath):
        wb = load_workbook(filepath)
    else:
        wb = Workbook()
        wb.remove(wb.active)  # Eliminar hoja por defecto

    # Obtener encabezados
    std_headers = get_headers("standard")
    vacio_headers = get_headers("vacio")
    if not std_headers or not vacio_headers:
        raise ValueError("No se pudieron definir los encabezados estándar.")

    # Nombres de hojas a crear
    sheet_names = [
        SHEET_SPLIST,
        SHEET_EQUIPOS,
        SHEET_EQ_NUEVOS,
        SHEET_EQ_PASIVOS,
        SHEET_VACIO,
        SHEET_EQ_DIFF_PT,
        SHEET_DUPLICADOS
    ]

    for sheet_name in sheet_names:
        sheet_exists = sheet_name in wb.sheetnames

        if sheet_name in [
                SHEET_EQ_NUEVOS,
                SHEET_EQ_PASIVOS,
                SHEET_EQ_DIFF_PT,
                SHEET_DUPLICADOS]:
            setup_sheet(wb, sheet_name, std_headers)

        elif sheet_name == SHEET_VACIO:
            setup_sheet(wb, sheet_name, vacio_headers)

        elif sheet_name in [SHEET_SPLIST, SHEET_EQUIPOS] and not sheet_exists:
            wb.create_sheet(title=sheet_name)

    wb.save(filepath)
