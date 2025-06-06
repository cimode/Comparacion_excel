#!/bin/bash

echo "🚀 Ejecutando Automatización de Equipos Schindler"
echo "=============================================="

if [ ! -d "env" ]; then
    echo "❌ Entorno virtual no encontrado. Ejecuta primero ./install.sh"
    exit 1
fi

source env/bin/activate
python3 main.py

echo ""
echo "✅ Ejecución completada. Revisa los resultados en el directorio output/"