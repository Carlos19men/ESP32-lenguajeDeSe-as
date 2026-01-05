"""
Arquitecturas de redes neuronales convolucionales para reconocimiento de lengua de senas
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2

def crear_cnn_simple(input_shape=(224, 224, 3), num_clases=27):
    """
    CNN simple para datasets pequenos o pruebas rapidas
    
    Args:
        input_shape: Forma de entrada (alto, ancho, canales)
        num_clases: Numero de clases a predecir
    
    Returns:
        Modelo Keras
    """
    model = models.Sequential([
        # Capa de entrada
        layers.Input(shape=input_shape),
        
        # Bloque 1
        layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Bloque 2
        layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Bloque 3
        layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Capas densas
        layers.Flatten(),
        layers.Dense(256, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        layers.Dense(num_clases, activation='softmax')
    ])
    
    return model

def crear_cnn_profunda(input_shape=(224, 224, 3), num_clases=27):
    """
    CNN mas profunda para datasets grandes
    
    Args:
        input_shape: Forma de entrada (alto, ancho, canales)
        num_clases: Numero de clases a predecir
    
    Returns:
        Modelo Keras
    """
    model = models.Sequential([
        # Capa de entrada
        layers.Input(shape=input_shape),
        
        # Bloque 1
        layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
        layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Bloque 2
        layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
        layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Bloque 3
        layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
        layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Bloque 4
        layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
        layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Capas densas
        layers.Flatten(),
        layers.Dense(512, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        layers.Dense(256, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        layers.Dense(num_clases, activation='softmax')
    ])
    
    return model

def crear_transfer_learning(input_shape=(224, 224, 3), num_clases=27, entrenable=False):
    """
    Modelo usando transfer learning con MobileNetV2
    Ideal para datasets medianos
    
    Args:
        input_shape: Forma de entrada (alto, ancho, canales)
        num_clases: Numero de clases a predecir
        entrenable: Si True, permite entrenar las capas de MobileNetV2
    
    Returns:
        Modelo Keras
    """
    # Cargar MobileNetV2 pre-entrenado
    base_model = MobileNetV2(
        input_shape=input_shape,
        include_top=False,
        weights='imagenet'
    )
    
    # Congelar capas base si no es entrenable
    base_model.trainable = entrenable
    
    # Crear modelo
    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dense(256, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.5),
        layers.Dense(num_clases, activation='softmax')
    ])
    
    return model

def obtener_modelo(tipo='simple', input_shape=(224, 224, 3), num_clases=27):
    """
    Funcion helper para obtener un modelo segun el tipo
    
    Args:
        tipo: 'simple', 'profunda', o 'transfer'
        input_shape: Forma de entrada
        num_clases: Numero de clases
    
    Returns:
        Modelo Keras
    """
    if tipo == 'simple':
        return crear_cnn_simple(input_shape, num_clases)
    elif tipo == 'profunda':
        return crear_cnn_profunda(input_shape, num_clases)
    elif tipo == 'transfer':
        return crear_transfer_learning(input_shape, num_clases)
    else:
        raise ValueError(f"Tipo de modelo no reconocido: {tipo}")

if __name__ == "__main__":
    # Prueba de las arquitecturas
    print("=" * 60)
    print("ARQUITECTURAS CNN DISPONIBLES")
    print("=" * 60)
    
    print("\n1. CNN Simple:")
    model_simple = crear_cnn_simple()
    model_simple.summary()
    print(f"Parametros totales: {model_simple.count_params():,}")
    
    print("\n" + "=" * 60)
    print("\n2. CNN Profunda:")
    model_profunda = crear_cnn_profunda()
    model_profunda.summary()
    print(f"Parametros totales: {model_profunda.count_params():,}")
    
    print("\n" + "=" * 60)
    print("\n3. Transfer Learning (MobileNetV2):")
    model_transfer = crear_transfer_learning()
    model_transfer.summary()
    print(f"Parametros totales: {model_transfer.count_params():,}")
