"""
Script para descargar datasets publicos de lengua de senas
Soporta multiples fuentes: Kaggle, Roboflow, datasets directos
"""

import os
import sys
import zipfile
import requests
from pathlib import Path
import shutil
import json

class DescargadorDataset:
    def __init__(self, dataset_dir="modelo/dataset"):
        self.dataset_dir = dataset_dir
        self.train_dir = os.path.join(dataset_dir, "train")
        self.test_dir = os.path.join(dataset_dir, "test")
    
    def descargar_asl_alphabet_roboflow(self):
        """
        Descarga dataset ASL Alphabet desde Roboflow (publico, sin API key)
        Dataset: ~87,000 imagenes de A-Z
        """
        print("=" * 60)
        print("DESCARGANDO ASL ALPHABET DATASET")
        print("=" * 60)
        print("\nFuente: Roboflow Public Datasets")
        print("Clases: A-Z (26 letras)")
        print("Imagenes: ~3,000 por letra")
        
        # URL del dataset publico en Roboflow
        # Este es un dataset de ejemplo, puedes cambiarlo
        dataset_url = "https://universe.roboflow.com/ds/YOUR_DATASET_ID"
        
        print("\n⚠️  NOTA: Para descargar desde Roboflow:")
        print("1. Ve a: https://universe.roboflow.com/")
        print("2. Busca 'ASL Alphabet' o 'Sign Language'")
        print("3. Selecciona un dataset publico")
        print("4. Click en 'Download' → 'Folder Structure'")
        print("5. Copia el link de descarga")
        
        print("\n💡 Alternativa recomendada: Usar Kaggle (ver opcion 2)")
    
    def descargar_kaggle_manual(self):
        """
        Instrucciones para descargar manualmente desde Kaggle
        """
        print("=" * 60)
        print("DESCARGAR DATASET DESDE KAGGLE")
        print("=" * 60)
        
        print("\n📦 OPCION 1: ASL Alphabet Dataset (Recomendado)")
        print("   URL: https://www.kaggle.com/datasets/grassknoted/asl-alphabet")
        print("   Clases: 29 (A-Z + SPACE + DELETE + NOTHING)")
        print("   Imagenes: ~87,000 (3,000 por clase)")
        print("   Resolucion: 200x200 RGB")
        
        print("\n📦 OPCION 2: Sign Language MNIST")
        print("   URL: https://www.kaggle.com/datasets/datamunge/sign-language-mnist")
        print("   Clases: 24 (A-I, K-Y, sin J y Z)")
        print("   Imagenes: ~27,000")
        print("   Formato: CSV (28x28 grayscale)")
        
        print("\n" + "=" * 60)
        print("PASOS PARA DESCARGAR:")
        print("=" * 60)
        
        print("\n1. Instalar Kaggle CLI:")
        print("   pip install kaggle")
        
        print("\n2. Configurar API Key:")
        print("   a. Ve a https://www.kaggle.com/settings")
        print("   b. Scroll a 'API' → Click 'Create New Token'")
        print("   c. Descarga kaggle.json")
        print("   d. Muevelo a ~/.kaggle/kaggle.json")
        print("   e. chmod 600 ~/.kaggle/kaggle.json")
        
        print("\n3. Descargar dataset:")
        print("   # ASL Alphabet")
        print("   kaggle datasets download -d grassknoted/asl-alphabet")
        print("   ")
        print("   # Sign Language MNIST")
        print("   kaggle datasets download -d datamunge/sign-language-mnist")
        
        print("\n4. Ejecutar este script de nuevo con la opcion 3")
        
        return None
    
    def organizar_dataset_descargado(self, zip_path):
        """
        Organiza un dataset descargado en la estructura correcta
        
        Args:
            zip_path: Ruta al archivo ZIP descargado
        """
        print(f"\n📂 Organizando dataset desde: {zip_path}")
        
        if not os.path.exists(zip_path):
            print(f"❌ No se encontro el archivo: {zip_path}")
            return False
        
        # Crear directorio temporal
        temp_dir = "modelo/temp_dataset"
        os.makedirs(temp_dir, exist_ok=True)
        
        # Extraer ZIP
        print("📦 Extrayendo archivo...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)
        
        print("✅ Archivo extraido")
        
        # Detectar estructura
        self._detectar_y_organizar(temp_dir)
        
        # Limpiar
        shutil.rmtree(temp_dir)
        print("✅ Dataset organizado correctamente")
        
        return True
    
    def _detectar_y_organizar(self, temp_dir):
        """Detecta la estructura del dataset y la organiza"""
        
        # Buscar carpetas de clases
        subdirs = [d for d in os.listdir(temp_dir) if os.path.isdir(os.path.join(temp_dir, d))]
        
        # Si hay subcarpetas que parecen clases (A, B, C, etc.)
        clases_encontradas = [d for d in subdirs if len(d) <= 10]  # Nombres cortos
        
        if clases_encontradas:
            print(f"📊 Encontradas {len(clases_encontradas)} clases")
            self._organizar_por_carpetas(temp_dir, clases_encontradas)
        else:
            print("⚠️  No se detectaron carpetas de clases automaticamente")
            print("   Revisa manualmente la estructura en:", temp_dir)
    
    def _organizar_por_carpetas(self, source_dir, clases):
        """Organiza dataset que ya viene en carpetas por clase"""
        
        os.makedirs(self.train_dir, exist_ok=True)
        os.makedirs(self.test_dir, exist_ok=True)
        
        for clase in clases:
            source_path = os.path.join(source_dir, clase)
            
            if not os.path.isdir(source_path):
                continue
            
            # Obtener todas las imagenes
            imagenes = [f for f in os.listdir(source_path) 
                       if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            
            if not imagenes:
                continue
            
            # Split 80/20
            num_train = int(len(imagenes) * 0.8)
            train_imgs = imagenes[:num_train]
            test_imgs = imagenes[num_train:]
            
            # Crear directorios
            train_class_dir = os.path.join(self.train_dir, clase)
            test_class_dir = os.path.join(self.test_dir, clase)
            os.makedirs(train_class_dir, exist_ok=True)
            os.makedirs(test_class_dir, exist_ok=True)
            
            # Copiar imagenes
            for img in train_imgs:
                src = os.path.join(source_path, img)
                dst = os.path.join(train_class_dir, img)
                shutil.copy2(src, dst)
            
            for img in test_imgs:
                src = os.path.join(source_path, img)
                dst = os.path.join(test_class_dir, img)
                shutil.copy2(src, dst)
            
            print(f"  {clase}: {len(train_imgs)} train, {len(test_imgs)} test")
    
    def mostrar_estadisticas(self):
        """Muestra estadisticas del dataset organizado"""
        if not os.path.exists(self.train_dir):
            print("❌ No hay dataset organizado todavia")
            return
        
        print("\n" + "=" * 60)
        print("ESTADISTICAS DEL DATASET")
        print("=" * 60)
        
        clases = sorted(os.listdir(self.train_dir))
        
        total_train = 0
        total_test = 0
        
        for clase in clases:
            train_path = os.path.join(self.train_dir, clase)
            test_path = os.path.join(self.test_dir, clase)
            
            if os.path.isdir(train_path):
                train_count = len([f for f in os.listdir(train_path) 
                                  if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                test_count = len([f for f in os.listdir(test_path) 
                                 if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                
                total_train += train_count
                total_test += test_count
                
                print(f"{clase}: {train_count + test_count:5d} imagenes "
                      f"(Train: {train_count:4d}, Test: {test_count:4d})")
        
        print("=" * 60)
        print(f"TOTAL: {total_train + total_test} imagenes")
        print(f"  Train: {total_train}")
        print(f"  Test: {total_test}")
        print("=" * 60)

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Descargar dataset de lengua de senas')
    parser.add_argument('--opcion', type=int, default=1,
                       help='1: Instrucciones Kaggle, 2: Organizar ZIP descargado')
    parser.add_argument('--zip', type=str, default='',
                       help='Ruta al archivo ZIP descargado')
    
    args = parser.parse_args()
    
    descargador = DescargadorDataset()
    
    if args.opcion == 1:
        # Mostrar instrucciones de Kaggle
        descargador.descargar_kaggle_manual()
        
    elif args.opcion == 2:
        # Organizar dataset descargado
        if not args.zip:
            print("❌ Debes especificar la ruta al ZIP con --zip")
            print("Ejemplo: python3 descargar_dataset.py --opcion 2 --zip asl-alphabet.zip")
            return
        
        descargador.organizar_dataset_descargado(args.zip)
        descargador.mostrar_estadisticas()
    
    else:
        print("❌ Opcion no valida. Usa --opcion 1 o 2")

if __name__ == "__main__":
    main()
