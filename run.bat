@echo off
chcp 65001 >nul
echo 🚀 Ejecutando Automatización de Equipos Schindler
echo ==============================================

if not exist "env" (
    echo ❌ Entorno virtual no encontrado. Ejecuta primero install.bat
    pause
    exit /b 1
)

call env\Scripts\activate.bat
python main.py

echo.
echo ✅ Ejecución completada. Revisa los resultados en el directorio output\
pause