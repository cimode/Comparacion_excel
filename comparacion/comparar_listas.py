# comparacion/comparar_listas.py

import sys
import os
# Agregar el directorio padre al path para las importaciones
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from openpyxl import load_workbook
from modificacion_carga.constants import *
from comparacion.analisis_nuevos import procesar_equipos_nuevos
from comparacion.analisis_pasivos import procesar_equipos_pasivos
from comparacion.analisis_diff_pt import procesar_diff_pt
from comparacion.analisis_duplicados import procesar_duplicados
from comparacion.analisis_vacio import procesar_equipos_vacios
import glob

def ejecutar_comparacion(filepath):
    """
    Orquestador del proceso de comparación entre hojas:
    SPlist vs Equipos. Genera:
      - eq nuevos
      - eq pasivos
      - eq diff PT
      - duplicados
      - vacio
    """
    print("\n🔍 Iniciando comparación de hojas...")
    
    # Contar equipos en las hojas fuente
    wb = load_workbook(filepath)
    equipos_count = 0
    splist_count = 0
    
    if SHEET_EQUIPOS in wb.sheetnames:
        ws_eq = wb[SHEET_EQUIPOS]
        equipos_count = ws_eq.max_row - 1  # -1 para quitar header
    
    if SHEET_SPLIST in wb.sheetnames:
        ws_sp = wb[SHEET_SPLIST]
        splist_count = ws_sp.max_row - 1  # -1 para quitar header
    
    print(f"📊 Equipos encontrados en hoja Equipos: {equipos_count}")
    print(f"📊 Equipos encontrados en SPlist: {splist_count}")
    
    # Ejecutar análisis y capturar resultados
    nuevos = procesar_equipos_nuevos(filepath)
    pasivos = procesar_equipos_pasivos(filepath) 
    diff_pt = procesar_diff_pt(filepath)
    duplicados = procesar_duplicados(filepath)
    vacios = procesar_equipos_vacios(filepath)
    
    # Resumen final
    print("\n" + "="*60)
    print("📊 RESUMEN DE ANÁLISIS")
    print("="*60)
    print(f"📈 Equipos en hoja Equipos: {equipos_count}")
    print(f"📈 Equipos en SPlist: {splist_count}")
    print(f"🆕 Equipos nuevos: {nuevos if nuevos else 0}")
    print(f"😴 Equipos pasivos: {pasivos if pasivos else 0}")
    print(f"🔄 Equipos diferente PT: {diff_pt if diff_pt else 0}")
    print(f"👥 Equipos duplicados: {duplicados if duplicados else 0}")
    print(f"📋 Equipos con campos vacíos: {vacios if vacios else 0}")
    print("="*60)
    print("✅ Comparación finalizada.")

def obtener_archivo_mas_reciente():
    """
    Obtiene el archivo más reciente del directorio output
    """
    output_dir = "output"
    if not os.path.exists(output_dir):
        print(f"❌ Directorio {output_dir} no existe.")
        return None
    
    archivos = glob.glob(os.path.join(output_dir, "equipos_schindler_*.xlsx"))
    if not archivos:
        print(f"❌ No se encontraron archivos en {output_dir}")
        return None
    
    archivo_mas_reciente = max(archivos, key=os.path.getctime)
    return archivo_mas_reciente

if __name__ == "__main__":
    archivo = obtener_archivo_mas_reciente()
    if archivo:
        print(f"📄 Procesando archivo: {archivo}")
        ejecutar_comparacion(archivo)
    else:
        print("❌ No se pudo obtener un archivo para procesar.")
        print("💡 Ejecuta primero el proceso de configuración y carga.")
