@echo off
chcp 65001 >nul
echo 🚀 Instalador de Automatización de Equipos Schindler
echo =================================================

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python no está instalado. Por favor instálalo primero.
    pause
    exit /b 1
)

echo 📦 Creando entorno virtual...
if exist "env" (
    echo ⚠️  Entorno virtual ya existe. Recreando...
    rmdir /s /q env
)

python -m venv env
if errorlevel 1 (
    echo ❌ Error creando entorno virtual
    pause
    exit /b 1
)

echo 📥 Activando entorno virtual e instalando dependencias...
call env\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Error instalando dependencias
    pause
    exit /b 1
)

echo ⚙️  Configurando rutas de archivos...
if not exist ".env" (
    echo ❌ Archivo .env no encontrado. Creando uno por defecto...
    (
    echo SCHEDULE=manual
    echo FILE_SPLIST=C:\Users\%USERNAME%\Documents\equipos_schindler.xlsx
    echo FILE_EQUIPOS=C:\Users\%USERNAME%\Documents\XOBJ SEMANA ACTUAL.XLSX
    echo LOG_LEVEL=INFO
    echo LOG_TO_FILE=true
    echo OUTPUT_DIRECTORY=output
    echo KEEP_LAST_N_FILES=10
    ) > .env
)

echo.
echo 📝 Configuración actual en .env:
type .env
echo.

set /p modify_paths="¿Deseas modificar las rutas de archivos ahora? (y/N): "
if /i "%modify_paths%"=="y" (
    echo.
    set /p splist_path="Ruta completa del archivo SPlist: "
    set /p equipos_path="Ruta completa del archivo XOBJ SEMANA ACTUAL: "
    
    REM Crear archivo temporal con nueva configuración
    powershell -Command "(Get-Content .env) -replace 'FILE_SPLIST=.*', 'FILE_SPLIST=%splist_path%' | Set-Content .env"
    powershell -Command "(Get-Content .env) -replace 'FILE_EQUIPOS=.*', 'FILE_EQUIPOS=%equipos_path%' | Set-Content .env"
    
    echo ✅ Rutas actualizadas
)

echo.
echo ⏰ Configurando programación...
for /f "tokens=2 delims==" %%a in ('findstr "SCHEDULE=" .env') do set current_schedule=%%a

echo Programación actual: %current_schedule%
echo.
echo Opciones:
echo 1. manual - Solo ejecución manual
echo 2. HH:MM - Ejecución automática diaria (formato 24h)
echo.
set /p change_schedule="¿Deseas cambiar la programación? (y/N): "

if /i "%change_schedule%"=="y" (
    set /p new_schedule="Nuevo horario (manual o HH:MM): "
    powershell -Command "(Get-Content .env) -replace 'SCHEDULE=.*', 'SCHEDULE=%new_schedule%' | Set-Content .env"
    echo ✅ Horario actualizado a: %new_schedule%
    set current_schedule=%new_schedule%
)

echo.
echo 📅 Configurando tareas programadas...
python scheduler.py

REM Crear directorio de salida si no existe
if not exist "output" mkdir output

echo.
echo 🎉 ¡Instalación completada!
echo.
echo 📋 Resumen:
echo   • Entorno virtual: ✅ Creado en .\env
echo   • Dependencias: ✅ Instaladas
echo   • Configuración: ✅ En .env
echo   • Programación: ✅ %current_schedule%
echo.
echo 🔄 Para ejecutar manualmente:
echo   run.bat
echo.
echo ⚙️  Para modificar configuración:
echo   Edita el archivo .env
echo.
echo 🗑️  Para desinstalar:
echo   uninstall.bat

pause