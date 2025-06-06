from modificacion_carga.extraer_data import cargar_datos_externos
from modificacion_carga.modconfig import configurar_hojas
import time
import datetime
import sys
import os

# Agregar el directorio padre al path para las importaciones
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def generar_nombre_archivo_base(nombre_base="equipos_schindler"):
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"output/{nombre_base}_{timestamp}.xlsx"


def ejecutar_configuracion_y_carga():
    """
    Crea un nuevo archivo Excel con configuración y carga datos desde fuentes externas.
    """
    start_time = time.time()
    print("\n--- INICIO CONFIGURACIÓN Y CARGA ---\n")

    nombre_archivo = generar_nombre_archivo_base()
    print(f"📄 Archivo destino generado: {nombre_archivo}")

    try:
        print("Paso 1: Configurando hojas...")
        configurar_hojas(nombre_archivo)
        print("✅ Paso 1 completado.")

        print("Paso 2: Cargando datos externos...")
        cargar_datos_externos(nombre_archivo)
        print("✅ Paso 2 completado.")

    except Exception as e:
        print("❌ Error durante la configuración o carga:")
        print(e)
        return

    duracion = round(time.time() - start_time, 2)
    print("\n--- FIN CONFIGURACIÓN Y CARGA ---")
    print(f"⏱️ Tiempo total: {duracion} segundos.")
    print(f"✅ Archivo creado correctamente: {nombre_archivo}")


if __name__ == "__main__":
    ejecutar_configuracion_y_carga()
