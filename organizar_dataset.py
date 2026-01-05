#!/usr/bin/env python3
"""
Script rapido para organizar el dataset ASL ya descomprimido
"""

import os
import shutil
from pathlib import Path
import random

def organizar_dataset_asl():
    """Organiza el dataset ASL en train/test"""
    
    # Rutas
    source_dir = "modelo/temp_asl/asl_alphabet_train/asl_alphabet_train"
    train_dir = "modelo/dataset/train"
    test_dir = "modelo/dataset/test"
    
    # Crear directorios
    os.makedirs(train_dir, exist_ok=True)
    os.makedirs(test_dir, exist_ok=True)
    
    print("=" * 60)
    print("ORGANIZANDO DATASET ASL")
    print("=" * 60)
    
    if not os.path.exists(source_dir):
        print(f"❌ No se encontro: {source_dir}")
        return
    
    # Obtener carpetas de clases
    clases = [d for d in os.listdir(source_dir) 
             if os.path.isdir(os.path.join(source_dir, d))]
    
    print(f"\n📊 Encontradas {len(clases)} clases")
    
    total_train = 0
    total_test = 0
    
    for clase in sorted(clases):
        source_path = os.path.join(source_dir, clase)
        
        # Obtener imagenes
        imagenes = [f for f in os.listdir(source_path) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        if not imagenes:
            continue
        
        # Mezclar y dividir 80/20
        random.shuffle(imagenes)
        split_idx = int(len(imagenes) * 0.8)
        train_imgs = imagenes[:split_idx]
        test_imgs = imagenes[split_idx:]
        
        # Crear directorios de clase
        train_class_dir = os.path.join(train_dir, clase)
        test_class_dir = os.path.join(test_dir, clase)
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
        
        total_train += len(train_imgs)
        total_test += len(test_imgs)
        
        print(f"  {clase}: {len(imagenes):4d} imagenes "
              f"(Train: {len(train_imgs):4d}, Test: {len(test_imgs):4d})")
    
    print("\n" + "=" * 60)
    print(f"✅ DATASET ORGANIZADO")
    print(f"   Total: {total_train + total_test} imagenes")
    print(f"   Train: {total_train}")
    print(f"   Test: {total_test}")
    print("=" * 60)
    
    print("\n🗑️  Limpiando archivos temporales...")
    shutil.rmtree("modelo/temp_asl")
    print("✅ Limpieza completada")
    
    print("\n🚀 Siguiente paso:")
    print("   python3 modelo/entrenar_modelo.py --modelo transfer --epochs 40")

if __name__ == "__main__":
    organizar_dataset_asl()
