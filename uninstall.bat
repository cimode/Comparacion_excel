@echo off
chcp 65001 >nul
echo 🗑️  Desinstalador de Automatización de Equipos Schindler
echo =====================================================

echo 📅 Eliminando tareas programadas...
if exist "scheduler.py" (
    if exist "env\Scripts\activate.bat" call env\Scripts\activate.bat
    python scheduler.py remove
)

echo 🧹 Eliminando entorno virtual...
if exist "env" (
    rmdir /s /q env
    echo ✅ Entorno virtual eliminado
) else (
    echo ⚠️  Entorno virtual no encontrado
)

echo 📁 ¿Deseas eliminar también los archivos de configuración y resultados?
echo   - Archivo .env (configuración)
echo   - Directorio output\ (resultados generados)
echo.
set /p remove_data="¿Eliminar archivos de datos? (y/N): "

if /i "%remove_data%"=="y" (
    if exist ".env" (
        del .env
        echo ✅ Archivo .env eliminado
    )
    
    if exist "output" (
        rmdir /s /q output
        echo ✅ Directorio output\ eliminado
    )
) else (
    echo 📋 Archivos de configuración y resultados conservados
)

echo.
echo ✅ ¡Desinstalación completada!
echo.
echo 🔄 Para reinstalar, ejecuta:
echo   install.bat
echo.
pause