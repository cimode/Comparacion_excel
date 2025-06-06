# 🏢 Automatización de Equipos Schindler

## 📋 Descripción
Sistema automatizado para análisis y comparación de equipos Schindler. Procesa datos de Excel y genera informes automáticos con:

- ✅ **Equipos nuevos** - Equipos en 'Equipos' que no están en 'SPlist'
- ✅ **Equipos pasivos** - Equipos dados de baja o con estado 'P'
- ✅ **Diferencias PT** - Equipos con diferente puesto de trabajo
- ✅ **Duplicados** - Registros duplicados en SPlist

## 🚀 Instalación Rápida

### Windows
1. **Descomprimir** el archivo zip en una carpeta
2. **Doble clic** en `install.bat`
3. ✅ ¡Listo!

### Linux/Mac
1. **Descomprimir** el archivo zip en una carpeta
2. **Abrir terminal** en la carpeta
3. **Ejecutar:** `./install.sh`
4. ✅ ¡Listo!

## ⚙️ Configuración Inicial

### 1. Configurar archivos de entrada
Editar el archivo **`.env`** con las rutas de tus archivos Excel:

```bash
# Rutas de archivos Excel (OBLIGATORIO CONFIGURAR)
FILE_SPLIST=/ruta/completa/a/tu/archivo_splist.xlsx
FILE_EQUIPOS=/ruta/completa/a/tu/archivo_equipos.xlsx

# Programación automática (opcional)
SCHEDULE=manual
# Para ejecución automática usar formato: SCHEDULE=14:30

# Configuraciones opcionales
OUTPUT_DIRECTORY=output
KEEP_LAST_N_FILES=10
LOG_LEVEL=INFO
```

### 2. Rutas de archivos (ejemplos)

**Windows:**
```bash
FILE_SPLIST=C:\Documents\equipos_schindler.xlsx
FILE_EQUIPOS=C:\Documents\XOBJ SEMANA ACTUAL.XLSX
```

**Linux/Mac:**
```bash
FILE_SPLIST=/home/usuario/Documents/equipos_schindler.xlsx
FILE_EQUIPOS=/home/usuario/Documents/XOBJ SEMANA ACTUAL.XLSX
```

## 🏃‍♂️ Ejecución

### Opción 1: Manual (Recomendado)
**Windows:** Doble clic en `run.bat`
**Linux/Mac:** `./run.sh`

### Opción 2: Programada automáticamente
1. En `.env` cambiar: `SCHEDULE=14:30` (ejemplo para 2:30 PM)
2. **Windows:** `install.bat` (configura tarea automática)
3. **Linux:** `install.sh` (configura cron)

## 📊 Resultados

Los archivos de salida se guardan en la carpeta **`output/`** con nombres como:
```
equipos_schindler_20240606_143052.xlsx
```

### Hojas generadas:
- **`eq nuevos`** - Equipos nuevos encontrados
- **`eq pasivos`** - Equipos con estado pasivo o dados de baja
- **`eq diff PT`** - Equipos con diferencias en puesto de trabajo
- **`duplicados`** - Registros duplicados en SPlist

## 🛠️ Comandos Útiles

### Ejecutar manualmente
```bash
# Windows
run.bat

# Linux/Mac
./run.sh
```

### Programar automáticamente
```bash
# Windows
install.bat

# Linux/Mac
./install.sh
```

### Desinstalar/Desprogramar
```bash
# Windows
uninstall.bat

# Linux/Mac
./uninstall.sh
```

## ❌ Solución de Problemas

### Error: "Archivo no encontrado"
- ✅ Verificar que las rutas en `.env` sean correctas
- ✅ Verificar que los archivos Excel existan
- ✅ En Windows usar `\` o `\\` en las rutas

### Error: "No se encontraron columnas"
- ✅ Verificar que los archivos Excel tengan las columnas esperadas
- ✅ Los nombres de columnas son case-sensitive

### Permisos (Linux/Mac)
```bash
chmod +x install.sh run.sh uninstall.sh
```

## 📁 Estructura de Archivos

```
📁 schindler_automation/
├── 📄 README.md              # Este archivo
├── 📄 .env                   # Configuración (EDITAR AQUÍ)
├── 📄 main.py                # Script principal
├── 📄 requirements.txt       # Dependencias Python
├── 📁 output/                # Archivos de salida
├── 📁 comparacion/           # Módulos de análisis
├── 📁 modificacion_carga/    # Módulos de carga
└── 🚀 Scripts de ejecución:
    ├── install.bat/sh        # Instalación
    ├── run.bat/sh           # Ejecución manual
    └── uninstall.bat/sh     # Desinstalación
```

## 🆘 Soporte

### Logs de ejecución
Los logs se guardan automáticamente en `output/automation.log`

### Verificar instalación
```bash
# Windows
run.bat

# Linux/Mac
./run.sh
```

Si todo está bien configurado, verás:
```
🚀 INICIANDO AUTOMATIZACIÓN COMPLETA DE ANÁLISIS SCHINDLER
✅ Equipos nuevos procesados...
✅ Equipos pasivos procesados...
🎉 AUTOMATIZACIÓN COMPLETADA EXITOSAMENTE
```

---
📞 **¿Necesitas ayuda?** Contacta al administrador del sistema.