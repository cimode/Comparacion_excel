from openpyxl import load_workbook
import os
from .constants import FILE_SPLIST, FILE_EQUIPOS, SHEET_SPLIST, SHEET_EQUIPOS


def copiar_desde_archivo_externo(
        ruta_archivo,
        nombre_hoja_destino,
        libro_destino):
    if not os.path.exists(ruta_archivo):
        print(f"❌ Archivo no encontrado: {ruta_archivo}")
        return False

    if nombre_hoja_destino not in libro_destino.sheetnames:
        print(f"❌ Hoja destino '{nombre_hoja_destino}' no encontrada.")
        return False

    try:
        libro_fuente = load_workbook(ruta_archivo, data_only=True)
        if not libro_fuente.sheetnames:
            print(f"⚠️ El archivo '{ruta_archivo}' no contiene hojas.")
            return False

        hoja_fuente = libro_fuente.active
        hoja_destino = libro_destino[nombre_hoja_destino]

        hoja_destino.delete_rows(1, hoja_destino.max_row)

        for row in hoja_fuente.iter_rows(values_only=True):
            hoja_destino.append(list(row))

        libro_fuente.close()
        return True

    except Exception as e:
        print(
            f"❌ Error copiando desde {ruta_archivo} → {nombre_hoja_destino}: {e}")
        return False


def cargar_datos_externos(filepath_destino):
    try:
        libro_destino = load_workbook(filepath_destino)

        print(f"📥 Cargando datos desde: {FILE_SPLIST} → {SHEET_SPLIST}")
        exito_splist = copiar_desde_archivo_externo(
            FILE_SPLIST, SHEET_SPLIST, libro_destino)

        if exito_splist:
            print(f"📥 Cargando datos desde: {FILE_EQUIPOS} → {SHEET_EQUIPOS}")
            exito_equipos = copiar_desde_archivo_externo(
                FILE_EQUIPOS, SHEET_EQUIPOS, libro_destino)
        else:
            print("⚠️ Falló carga de SPlist. Omitiendo Equipos.")
            exito_equipos = False

        libro_destino.save(filepath_destino)

        if exito_splist and exito_equipos:
            print("✅ Datos cargados exitosamente desde ambos archivos.")
        elif exito_splist:
            print("⚠️ SPlist cargado. Equipos falló.")
        else:
            print("❌ Falló la carga completa.")

    except Exception as e:
        print(f"❌ Error general en carga de datos externos: {e}")
