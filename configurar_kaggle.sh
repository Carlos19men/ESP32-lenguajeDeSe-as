#!/bin/bash
# Script para configurar Kaggle con tu API token

echo "Configurando Kaggle API..."

# Crear directorio .kaggle si no existe
mkdir -p ~/.kaggle

# Crear archivo kaggle.json
# IMPORTANTE: Reemplaza "tu_username" con tu username de Kaggle
cat > ~/.kaggle/kaggle.json << 'EOF'
{
  "username": "jotapert",
  "key": "KGAT_b53d991fbb6fc9c1febd77017c2fce60"
}
EOF

# Establecer permisos correctos
chmod 600 ~/.kaggle/kaggle.json

echo "✅ Kaggle configurado correctamente"
echo "Archivo creado en: ~/.kaggle/kaggle.json"
echo ""
echo "Ahora puedes descargar datasets con:"
echo "  kaggle datasets download -d grassknoted/asl-alphabet"
