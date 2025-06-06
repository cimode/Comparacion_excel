#!/bin/bash

echo "🚀 Instalador de Automatización de Equipos Schindler"
echo "================================================="

# Verificar si Python3 está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 no está instalado. Por favor instálalo primero."
    exit 1
fi

echo "📦 Creando entorno virtual..."
if [ -d "env" ]; then
    echo "⚠️  Entorno virtual ya existe. Recreando..."
    rm -rf env
fi

python3 -m venv env
if [ $? -ne 0 ]; then
    echo "❌ Error creando entorno virtual"
    exit 1
fi

echo "📥 Activando entorno virtual e instalando dependencias..."
source env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Error instalando dependencias"
    exit 1
fi

echo "⚙️  Configurando rutas de archivos..."
if [ ! -f ".env" ]; then
    echo "❌ Archivo .env no encontrado. Creando uno por defecto..."
    cat > .env << EOF
SCHEDULE=manual
FILE_SPLIST=/home/user/Documents/equipos_schindler.xlsx
FILE_EQUIPOS=/home/user/Documents/XOBJ SEMANA ACTUAL.XLSX
LOG_LEVEL=INFO
LOG_TO_FILE=true
OUTPUT_DIRECTORY=output
KEEP_LAST_N_FILES=10
EOF
fi

echo ""
echo "📝 Configuración actual en .env:"
cat .env
echo ""

read -p "¿Deseas modificar las rutas de archivos ahora? (y/N): " modify_paths
if [[ $modify_paths =~ ^[Yy]$ ]]; then
    echo ""
    read -p "Ruta completa del archivo SPlist: " splist_path
    read -p "Ruta completa del archivo XOBJ SEMANA ACTUAL: " equipos_path
    
    # Actualizar .env
    sed -i "s|FILE_SPLIST=.*|FILE_SPLIST=$splist_path|g" .env
    sed -i "s|FILE_EQUIPOS=.*|FILE_EQUIPOS=$equipos_path|g" .env
    
    echo "✅ Rutas actualizadas"
fi

echo ""
echo "⏰ Configurando programación..."
current_schedule=$(grep "SCHEDULE=" .env | cut -d'=' -f2)

echo "Programación actual: $current_schedule"
echo ""
echo "Opciones:"
echo "1. manual - Solo ejecución manual"
echo "2. HH:MM - Ejecución automática diaria (formato 24h)"
echo ""
read -p "¿Deseas cambiar la programación? (y/N): " change_schedule

if [[ $change_schedule =~ ^[Yy]$ ]]; then
    read -p "Nuevo horario (manual o HH:MM): " new_schedule
    sed -i "s|SCHEDULE=.*|SCHEDULE=$new_schedule|g" .env
    echo "✅ Horario actualizado a: $new_schedule"
    current_schedule=$new_schedule
fi

echo ""
echo "📅 Configurando tareas programadas..."
python3 scheduler.py

# Crear directorio de salida si no existe
mkdir -p output

echo ""
echo "🎉 ¡Instalación completada!"
echo ""
echo "📋 Resumen:"
echo "  • Entorno virtual: ✅ Creado en ./env"
echo "  • Dependencias: ✅ Instaladas"
echo "  • Configuración: ✅ En .env"
echo "  • Programación: ✅ $current_schedule"
echo ""
echo "🔄 Para ejecutar manualmente:"
echo "  ./run.sh"
echo ""
echo "⚙️  Para modificar configuración:"
echo "  Edita el archivo .env"
echo ""
echo "🗑️  Para desinstalar:"
echo "  ./uninstall.sh"