"""
Script para entrenar modelo CNN de reconocimiento de lengua de senas
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
import matplotlib.pyplot as plt
import os
import sys
import argparse
import numpy as np

# Agregar path para importar modulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ultis.config import Config
from modelo.arquitectura_cnn import obtener_modelo

class EntrenadorCNN:
    def __init__(self, dataset_dir="modelo/dataset", tipo_modelo='simple', 
                 batch_size=32, epochs=50, learning_rate=0.001):
        """
        Inicializa el entrenador
        
        Args:
            dataset_dir: Directorio del dataset
            tipo_modelo: 'simple', 'profunda', o 'transfer'
            batch_size: Tamano del batch
            epochs: Numero de epocas
            learning_rate: Tasa de aprendizaje
        """
        self.dataset_dir = dataset_dir
        self.train_dir = os.path.join(dataset_dir, "train")
        self.test_dir = os.path.join(dataset_dir, "test")
        self.tipo_modelo = tipo_modelo
        self.batch_size = batch_size
        self.epochs = epochs
        self.learning_rate = learning_rate
        self.modelo = None
        self.history = None
        
        # Configuracion
        self.img_size = Config.MODEL_INPUT_SIZE
        self.num_clases = len(Config.CLASES)
        
        self.verificar_dataset()
    
    def verificar_dataset(self):
        """Verifica que el dataset exista y tenga datos"""
        if not os.path.exists(self.train_dir):
            raise Exception(f"No se encontro directorio de entrenamiento: {self.train_dir}")
        
        if not os.path.exists(self.test_dir):
            raise Exception(f"No se encontro directorio de test: {self.test_dir}")
        
        # Contar imagenes
        train_count = sum([len(files) for r, d, files in os.walk(self.train_dir)])
        test_count = sum([len(files) for r, d, files in os.walk(self.test_dir)])
        
        print(f"✅ Dataset encontrado:")
        print(f"   Train: {train_count} imagenes")
        print(f"   Test: {test_count} imagenes")
        
        if train_count < 100:
            print("⚠️  ADVERTENCIA: Dataset muy pequeno. Recomendado: >500 imagenes por clase")
    
    def crear_generadores(self):
        """Crea generadores de datos con augmentacion"""
        # Generador de entrenamiento con augmentacion
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            shear_range=0.2,
            zoom_range=0.2,
            horizontal_flip=True,
            fill_mode='nearest',
            validation_split=0.1  # 10% para validacion
        )
        
        # Generador de test sin augmentacion
        test_datagen = ImageDataGenerator(rescale=1./255)
        
        # Crear generadores
        train_generator = train_datagen.flow_from_directory(
            self.train_dir,
            target_size=self.img_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            subset='training',
            shuffle=True
        )
        
        val_generator = train_datagen.flow_from_directory(
            self.train_dir,
            target_size=self.img_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            subset='validation',
            shuffle=True
        )
        
        test_generator = test_datagen.flow_from_directory(
            self.test_dir,
            target_size=self.img_size,
            batch_size=self.batch_size,
            class_mode='categorical',
            shuffle=False
        )
        
        return train_generator, val_generator, test_generator
    
    def crear_modelo(self):
        """Crea y compila el modelo"""
        print(f"\nCreando modelo: {self.tipo_modelo}")
        
        self.modelo = obtener_modelo(
            tipo=self.tipo_modelo,
            input_shape=(*self.img_size, 3),
            num_clases=self.num_clases
        )
        
        # Compilar
        self.modelo.compile(
            optimizer=keras.optimizers.Adam(learning_rate=self.learning_rate),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        print("\n✅ Modelo creado y compilado")
        self.modelo.summary()
    
    def crear_callbacks(self):
        """Crea callbacks para el entrenamiento"""
        callbacks = [
            # Guardar mejor modelo
            ModelCheckpoint(
                'modelo/entrenamiento/mejor_modelo.h5',
                monitor='val_accuracy',
                save_best_only=True,
                mode='max',
                verbose=1
            ),
            
            # Early stopping
            EarlyStopping(
                monitor='val_loss',
                patience=10,
                restore_best_weights=True,
                verbose=1
            ),
            
            # Reducir learning rate
            ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.5,
                patience=5,
                min_lr=1e-7,
                verbose=1
            )
        ]
        
        return callbacks
    
    def entrenar(self):
        """Ejecuta el entrenamiento"""
        print("\n" + "=" * 60)
        print("INICIANDO ENTRENAMIENTO")
        print("=" * 60)
        
        # Crear generadores
        train_gen, val_gen, test_gen = self.crear_generadores()
        
        # Crear modelo
        self.crear_modelo()
        
        # Callbacks
        callbacks = self.crear_callbacks()
        
        # Entrenar
        print(f"\nEntrenando por {self.epochs} epocas...")
        self.history = self.modelo.fit(
            train_gen,
            validation_data=val_gen,
            epochs=self.epochs,
            callbacks=callbacks,
            verbose=1
        )
        
        # Evaluar en test set
        print("\n" + "=" * 60)
        print("EVALUACION EN TEST SET")
        print("=" * 60)
        test_loss, test_acc = self.modelo.evaluate(test_gen)
        print(f"\nTest Loss: {test_loss:.4f}")
        print(f"Test Accuracy: {test_acc:.4f} ({test_acc*100:.2f}%)")
        
        # Guardar modelo final
        modelo_path = 'modelo/entrenamiento/modelo_entrenado.h5'
        self.modelo.save(modelo_path)
        print(f"\n✅ Modelo guardado en: {modelo_path}")
        
        return self.history
    
    def graficar_resultados(self):
        """Grafica las curvas de entrenamiento"""
        if self.history is None:
            print("No hay historial de entrenamiento")
            return
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        # Accuracy
        ax1.plot(self.history.history['accuracy'], label='Train')
        ax1.plot(self.history.history['val_accuracy'], label='Validation')
        ax1.set_title('Model Accuracy')
        ax1.set_xlabel('Epoch')
        ax1.set_ylabel('Accuracy')
        ax1.legend()
        ax1.grid(True)
        
        # Loss
        ax2.plot(self.history.history['loss'], label='Train')
        ax2.plot(self.history.history['val_loss'], label='Validation')
        ax2.set_title('Model Loss')
        ax2.set_xlabel('Epoch')
        ax2.set_ylabel('Loss')
        ax2.legend()
        ax2.grid(True)
        
        plt.tight_layout()
        plt.savefig('modelo/entrenamiento/training_history.png')
        print("✅ Graficas guardadas en: modelo/entrenamiento/training_history.png")
        plt.show()

def main():
    parser = argparse.ArgumentParser(description='Entrenar modelo CNN para lengua de senas')
    parser.add_argument('--modelo', type=str, default='simple', 
                       choices=['simple', 'profunda', 'transfer'],
                       help='Tipo de modelo a entrenar')
    parser.add_argument('--epochs', type=int, default=50,
                       help='Numero de epocas')
    parser.add_argument('--batch-size', type=int, default=32,
                       help='Tamano del batch')
    parser.add_argument('--lr', type=float, default=0.001,
                       help='Learning rate')
    parser.add_argument('--dataset', type=str, default='modelo/dataset',
                       help='Directorio del dataset')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("ENTRENAMIENTO DE MODELO CNN - LENGUA DE SENAS")
    print("=" * 60)
    print(f"\nConfiguracion:")
    print(f"  Modelo: {args.modelo}")
    print(f"  Epocas: {args.epochs}")
    print(f"  Batch size: {args.batch_size}")
    print(f"  Learning rate: {args.lr}")
    print(f"  Dataset: {args.dataset}")
    
    # Crear entrenador
    entrenador = EntrenadorCNN(
        dataset_dir=args.dataset,
        tipo_modelo=args.modelo,
        batch_size=args.batch_size,
        epochs=args.epochs,
        learning_rate=args.lr
    )
    
    # Entrenar
    entrenador.entrenar()
    
    # Graficar
    entrenador.graficar_resultados()
    
    print("\n✅ Entrenamiento completado!")

if __name__ == "__main__":
    main()
