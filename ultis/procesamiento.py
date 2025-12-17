import cv2
import numpy as np

def extraer_roi_mano(frame, x=50, y=50, size=250):
    """Extrae región de interés para la mano"""
    return frame[y:y+size, x:x+size]

def aplicar_filtros(frame):
    """Aplica filtros para mejorar la detección"""
    # Convertir a escala de grises
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Aplicar desenfoque gaussiano
    blur = cv2.GaussianBlur(gris, (5, 5), 0)
    
    # Ecualizar histograma para mejorar contraste
    ecualizado = cv2.equalizeHist(blur)
    
    return ecualizado

def normalizar_imagen(imagen, tamaño=(224, 224)):
    """Normaliza la imagen para el modelo"""
    # Redimensionar
    resized = cv2.resize(imagen, tamaño)
    
    # Normalizar valores de píxeles
    normalizada = resized.astype('float32') / 255.0
    
    # Añadir dimensión del batch si es necesario
    if len(normalizada.shape) == 3:
        normalizada = np.expand_dims(normalizada, axis=0)
    
    return normalizada