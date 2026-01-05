import numpy as np
import cv2
import tensorflow as tf
from tensorflow import keras
import os

class ModeloPredictor:
    def __init__(self, modelo_path, clases, umbral_confianza=0.7):
        """
        Inicializa el predictor del modelo CNN
        
        Args:
            modelo_path: Ruta al archivo .h5 del modelo
            clases: Lista de clases (letras) que el modelo puede predecir
            umbral_confianza: Confianza minima para aceptar una prediccion
        """
        self.modelo_path = modelo_path
        self.clases = clases
        self.umbral_confianza = umbral_confianza
        self.modelo = None
        self.cargar_modelo()
        
    def cargar_modelo(self):
        """Carga el modelo entrenado"""
        if not os.path.exists(self.modelo_path):
            raise FileNotFoundError(f"No se encontro el modelo en: {self.modelo_path}")
        
        try:
            self.modelo = keras.models.load_model(self.modelo_path)
            print(f"✅ Modelo cargado exitosamente desde {self.modelo_path}")
            print(f"   Input shape: {self.modelo.input_shape}")
            print(f"   Clases disponibles: {len(self.clases)}")
        except Exception as e:
            raise Exception(f"Error al cargar el modelo: {e}")
    
    def preprocesar_frame(self, frame, target_size=(224, 224)):
        """
        Preprocesa el frame para el modelo
        
        Args:
            frame: Frame de la camara (BGR)
            target_size: Tamaño esperado por el modelo
            
        Returns:
            Frame preprocesado listo para prediccion
        """
        # Convertir a RGB si es necesario
        if len(frame.shape) == 3 and frame.shape[2] == 3:
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        else:
            frame_rgb = frame
        
        # Redimensionar
        frame_resized = cv2.resize(frame_rgb, target_size)
        
        # Normalizar (0-1)
        frame_normalizado = frame_resized.astype('float32') / 255.0
        
        # Añadir dimension del batch
        frame_batch = np.expand_dims(frame_normalizado, axis=0)
        
        return frame_batch
    
    def predecir(self, frame):
        """
        Realiza prediccion sobre un frame
        
        Args:
            frame: Frame de la camara
            
        Returns:
            tupla: (letra_predicha, confianza) o (None, 0.0) si no supera el umbral
        """
        if self.modelo is None:
            print("⚠️  Modelo no cargado")
            return None, 0.0
        
        try:
            # Preprocesar
            frame_procesado = self.preprocesar_frame(frame)
            
            # Predecir
            predicciones = self.modelo.predict(frame_procesado, verbose=0)
            
            # Obtener clase con mayor probabilidad
            idx_max = np.argmax(predicciones[0])
            confianza = predicciones[0][idx_max]
            
            # Verificar umbral
            if confianza >= self.umbral_confianza:
                letra = self.clases[idx_max]
                return letra, float(confianza)
            else:
                return None, float(confianza)
                
        except Exception as e:
            print(f"❌ Error en prediccion: {e}")
            return None, 0.0
    
    def predecir_con_roi(self, frame, x, y, w, h):
        """
        Predice usando una region de interes (ROI)
        
        Args:
            frame: Frame completo
            x, y, w, h: Coordenadas y dimensiones del ROI
            
        Returns:
            tupla: (letra_predicha, confianza, roi_frame)
        """
        # Extraer ROI
        roi = frame[y:y+h, x:x+w]
        
        if roi.size == 0:
            return None, 0.0, None
        
        # Predecir sobre el ROI
        letra, confianza = self.predecir(roi)
        
        return letra, confianza, roi
