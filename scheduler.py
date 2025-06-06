#!/usr/bin/env python3
"""
Scheduler para la automatización de equipos Schindler
Maneja la programación automática en Windows y Linux
"""

import os
import sys
import platform
import subprocess
from pathlib import Path
from dotenv import load_dotenv


def load_config():
    """Carga la configuración del archivo .env"""
    load_dotenv()
    return {
        'schedule': os.getenv('SCHEDULE', 'manual'),
        'file_splist': os.getenv('FILE_SPLIST', ''),
        'file_equipos': os.getenv('FILE_EQUIPOS', ''),
        'log_level': os.getenv('LOG_LEVEL', 'INFO')
    }


def is_windows():
    """Detecta si está ejecutándose en Windows"""
    return platform.system().lower() == 'windows'


def get_script_path():
    """Obtiene la ruta absoluta del directorio del script"""
    return Path(__file__).parent.absolute()


def setup_linux_cron(schedule_time):
    """Configura cron en Linux"""
    script_path = get_script_path()
    command = f'cd "{script_path}" && source env/bin/activate && python3 main.py >> output/automation.log 2>&1'

    # Convertir HH:MM a formato cron (minuto hora * * *)
    hour, minute = schedule_time.split(':')
    cron_time = f"{minute} {hour} * * *"

    # Agregar entrada a crontab
    cron_entry = f'{cron_time} {command} # schindler_automation'

    try:
        # Obtener crontab actual
        result = subprocess.run(
            ['crontab', '-l'], capture_output=True, text=True)
        current_cron = result.stdout if result.returncode == 0 else ""

        # Verificar si ya existe
        if 'schindler_automation' not in current_cron:
            new_cron = current_cron + f'\n{cron_entry}\n'

            # Escribir nuevo crontab
            process = subprocess.Popen(
                ['crontab', '-'], stdin=subprocess.PIPE, text=True)
            process.communicate(input=new_cron)

            print(
                f"✅ Tarea programada para ejecutarse diariamente a las {schedule_time}")
        else:
            print("✅ Tarea ya estaba programada")

    except Exception as e:
        print(f"❌ Error configurando cron: {e}")
        return False

    return True


def setup_windows_task(schedule_time):
    """Configura tarea programada en Windows"""
    script_path = get_script_path()
    python_exe = script_path / "env" / "Scripts" / "python.exe"
    main_script = script_path / "main.py"

    task_name = "SchindlerAutomation"

    # Comando para crear tarea programada
    cmd = [
        'schtasks', '/create',
        '/tn', task_name,
        '/tr', f'"{python_exe}" "{main_script}"',
        '/sc', 'daily',
        '/st', schedule_time,
        '/f'  # Forzar creación (sobrescribir si existe)
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=True)
        if result.returncode == 0:
            print(
                f"✅ Tarea programada para ejecutarse diariamente a las {schedule_time}")
            return True
        else:
            print(f"❌ Error creando tarea: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error configurando tarea de Windows: {e}")
        return False


def remove_linux_cron():
    """Elimina la tarea de cron en Linux"""
    try:
        result = subprocess.run(
            ['crontab', '-l'], capture_output=True, text=True)
        if result.returncode == 0:
            current_cron = result.stdout
            new_cron = '\n'.join([line for line in current_cron.split('\n')
                                  if 'schindler_automation' not in line])

            process = subprocess.Popen(
                ['crontab', '-'], stdin=subprocess.PIPE, text=True)
            process.communicate(input=new_cron)
            print("✅ Tarea programada eliminada")
        return True
    except Exception as e:
        print(f"❌ Error eliminando cron: {e}")
        return False


def remove_windows_task():
    """Elimina la tarea programada en Windows"""
    try:
        cmd = ['schtasks', '/delete', '/tn', 'SchindlerAutomation', '/f']
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            shell=True)
        if result.returncode == 0:
            print("✅ Tarea programada eliminada")
        return True
    except Exception as e:
        print(f"❌ Error eliminando tarea de Windows: {e}")
        return False


def setup_schedule():
    """Configura la programación según el sistema operativo"""
    config = load_config()
    schedule = config['schedule'].lower()

    if schedule == 'manual':
        print("📋 Configurado para ejecución manual únicamente")
        return True

    # Validar formato HH:MM
    try:
        hour, minute = schedule.split(':')
        hour, minute = int(hour), int(minute)
        if not (0 <= hour <= 23 and 0 <= minute <= 59):
            raise ValueError("Hora inválida")
    except BaseException:
        print(f"❌ Formato de hora inválido: {schedule}. Use HH:MM o 'manual'")
        return False

    if is_windows():
        return setup_windows_task(schedule)
    else:
        return setup_linux_cron(schedule)


def remove_schedule():
    """Elimina la programación según el sistema operativo"""
    if is_windows():
        return remove_windows_task()
    else:
        return remove_linux_cron()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == 'remove':
        remove_schedule()
    else:
        setup_schedule()
