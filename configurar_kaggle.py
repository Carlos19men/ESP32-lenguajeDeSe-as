"""
Script para configurar Kaggle API con tu token
"""

import os
import json
from pathlib import Path

def configurar_kaggle(username, api_key):
    """
    Configura Kaggle API creando el archivo kaggle.json
    
    Args:
        username: Tu username de Kaggle
        api_key: Tu API token de Kaggle
    """
    # Directorio .kaggle en home
    kaggle_dir = Path.home() / '.kaggle'
    kaggle_dir.mkdir(exist_ok=True)
    
    # Archivo de configuracion
    kaggle_file = kaggle_dir / 'kaggle.json'
    
    # Crear configuracion
    config = {
        "username": username,
        "key": api_key
    }
    
    # Guardar
    with open(kaggle_file, 'w') as f:
        json.dump(config, f, indent=2)
    
    # Establecer permisos (solo lectura/escritura para el usuario)
    os.chmod(kaggle_file, 0o600)
    
    print("✅ Kaggle configurado correctamente")
    print(f"   Archivo: {kaggle_file}")
    print(f"   Username: {username}")
    print("\nAhora puedes descargar datasets con:")
    print("  kaggle datasets download -d grassknoted/asl-alphabet")

if __name__ == "__main__":
    print("=" * 60)
    print("CONFIGURACION DE KAGGLE API")
    print("=" * 60)
    
    # Solicitar datos
    print("\nPor favor ingresa tus credenciales de Kaggle:")
    username = input("Username de Kaggle: ").strip()
    
    if not username:
        print("❌ Username no puede estar vacio")
        exit(1)
    
    api_key = input("API Token: ").strip()
    
    if not api_key:
        print("❌ API Token no puede estar vacio")
        exit(1)
    
    # Configurar
    configurar_kaggle(username, api_key)
