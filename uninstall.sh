#!/bin/bash

echo "🗑️  Desinstalador de Automatización de Equipos Schindler"
echo "====================================================="

echo "📅 Eliminando tareas programadas..."
if [ -f "scheduler.py" ]; then
    source env/bin/activate 2>/dev/null
    python3 scheduler.py remove
fi

echo "🧹 Eliminando entorno virtual..."
if [ -d "env" ]; then
    rm -rf env
    echo "✅ Entorno virtual eliminado"
else
    echo "⚠️  Entorno virtual no encontrado"
fi

echo "📁 ¿Deseas eliminar también los archivos de configuración y resultados?"
echo "  - Archivo .env (configuración)"
echo "  - Directorio output/ (resultados generados)"
echo ""
read -p "¿Eliminar archivos de datos? (y/N): " remove_data

if [[ $remove_data =~ ^[Yy]$ ]]; then
    if [ -f ".env" ]; then
        rm .env
        echo "✅ Archivo .env eliminado"
    fi
    
    if [ -d "output" ]; then
        rm -rf output
        echo "✅ Directorio output/ eliminado"
    fi
else
    echo "📋 Archivos de configuración y resultados conservados"
fi

echo ""
echo "✅ ¡Desinstalación completada!"
echo ""
echo "🔄 Para reinstalar, ejecuta:"
echo "  ./install.sh"
echo ""