#!/usr/bin/env python3
"""
Script principal para la automatización de análisis de equipos Schindler

Este script ejecuta el proceso completo:
1. Configuración de hojas Excel
2. Carga de datos desde archivos externos
3. Análisis y comparación entre hojas
"""

from comparacion.comparar_listas import ejecutar_comparacion, obtener_archivo_mas_reciente
from modificacion_carga.config_carga import ejecutar_configuracion_y_carga
import time
import sys
import os

# Agregar el directorio actual al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


def main():
    """
    Ejecuta el proceso completo de análisis
    """
    print("🚀 INICIANDO AUTOMATIZACIÓN COMPLETA DE ANÁLISIS SCHINDLER")
    print("=" * 60)

    start_time = time.time()

    try:
        # Paso 1: Configuración y carga de datos
        print("\n📋 FASE 1: CONFIGURACIÓN Y CARGA DE DATOS")
        ejecutar_configuracion_y_carga()

        # Paso 2: Obtener el archivo más reciente para análisis
        print("\n🔍 FASE 2: ANÁLISIS Y COMPARACIÓN")
        archivo = obtener_archivo_mas_reciente()

        if archivo:
            print(f"📄 Procesando archivo: {archivo}")
            ejecutar_comparacion(archivo)
        else:
            print("❌ No se pudo obtener un archivo para procesar.")
            return False

        # Resumen final
        duracion_total = round(time.time() - start_time, 2)
        print("\n" + "=" * 60)
        print("🎉 AUTOMATIZACIÓN COMPLETADA EXITOSAMENTE")
        print(f"⏱️ Tiempo total: {duracion_total} segundos")
        print(f"📁 Archivo generado: {archivo}")
        print("\n📊 Revisa las siguientes hojas para los resultados:")
        print("   • eq nuevos    - Equipos nuevos encontrados")
        print("   • eq pasivos   - Equipos con estado pasivo")
        print("   • eq diff PT   - Diferencias en puesto de trabajo")
        print("   • duplicados   - Registros duplicados")
        print("   • Vacio        - Equipos con campos vacíos o incompletos")

        return True

    except Exception as e:
        print(f"❌ Error durante la ejecución: {e}")
        return False


if __name__ == "__main__":
    main()
