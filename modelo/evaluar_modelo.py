"""
Script para evaluar modelo CNN entrenado
Incluye matriz de confusion, metricas y prueba en tiempo real
"""

import tensorflow as tf
from tensorflow import keras
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix
import cv2
import os
import sys

# Agregar path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ultis.config import Config
from ultis.modelo_predictor import ModeloPredictor

class EvaluadorModelo:
    def __init__(self, modelo_path='modelo/entrenamiento/modelo_entrenado.h5',
                 test_dir='modelo/dataset/test'):
        """
        Inicializa el evaluador
        
        Args:
            modelo_path: Ruta al modelo entrenado
            test_dir: Directorio de test
        """
        self.modelo_path = modelo_path
        self.test_dir = test_dir
        self.modelo = None
        self.predictor = None
        self.clases = Config.CLASES
        
        self.cargar_modelo()
    
    def cargar_modelo(self):
        """Carga el modelo entrenado"""
        if not os.path.exists(self.modelo_path):
            raise Exception(f"Modelo no encontrado: {self.modelo_path}")
        
        self.modelo = keras.models.load_model(self.modelo_path)
        print(f"✅ Modelo cargado desde: {self.modelo_path}")
        
        # Crear predictor
        self.predictor = ModeloPredictor(
            modelo_path=self.modelo_path,
            clases=self.clases,
            umbral_confianza=0.0  # Sin umbral para evaluacion
        )
    
    def evaluar_test_set(self):
        """Evalua el modelo en el test set"""
        from tensorflow.keras.preprocessing.image import ImageDataGenerator
        
        print("\n" + "=" * 60)
        print("EVALUACION EN TEST SET")
        print("=" * 60)
        
        # Generador de test
        test_datagen = ImageDataGenerator(rescale=1./255)
        test_generator = test_datagen.flow_from_directory(
            self.test_dir,
            target_size=Config.MODEL_INPUT_SIZE,
            batch_size=32,
            class_mode='categorical',
            shuffle=False
        )
        
        # Evaluar
        loss, accuracy = self.modelo.evaluate(test_generator)
        print(f"\nTest Loss: {loss:.4f}")
        print(f"Test Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
        
        return test_generator
    
    def generar_matriz_confusion(self, test_generator):
        """Genera y visualiza la matriz de confusion"""
        print("\nGenerando matriz de confusion...")
        
        # Obtener predicciones
        y_pred = self.modelo.predict(test_generator)
        y_pred_classes = np.argmax(y_pred, axis=1)
        y_true = test_generator.classes
        
        # Matriz de confusion
        cm = confusion_matrix(y_true, y_pred_classes)
        
        # Visualizar
        plt.figure(figsize=(15, 12))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                   xticklabels=self.clases,
                   yticklabels=self.clases)
        plt.title('Matriz de Confusion')
        plt.ylabel('Verdadero')
        plt.xlabel('Predicho')
        plt.tight_layout()
        plt.savefig('modelo/entrenamiento/confusion_matrix.png')
        print("✅ Matriz de confusion guardada en: modelo/entrenamiento/confusion_matrix.png")
        plt.show()
        
        return y_true, y_pred_classes
    
    def generar_reporte(self, y_true, y_pred):
        """Genera reporte de clasificacion"""
        print("\n" + "=" * 60)
        print("REPORTE DE CLASIFICACION")
        print("=" * 60)
        
        report = classification_report(y_true, y_pred, 
                                       target_names=self.clases,
                                       digits=3)
        print(report)
        
        # Guardar reporte
        with open('modelo/entrenamiento/classification_report.txt', 'w') as f:
            f.write(report)
        print("\n✅ Reporte guardado en: modelo/entrenamiento/classification_report.txt")
    
    def prueba_tiempo_real(self):
        """Prueba el modelo en tiempo real con la camara"""
        print("\n" + "=" * 60)
        print("PRUEBA EN TIEMPO REAL")
        print("=" * 60)
        print("\nInstrucciones:")
        print("  - Coloca tu mano en el cuadro verde")
        print("  - El modelo predecira la letra")
        print("  - Presiona Q o ESC para salir")
        
        cap = cv2.VideoCapture(0)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        roi_x, roi_y, roi_size = Config.ROI_X, Config.ROI_Y, Config.ROI_SIZE
        
        cv2.namedWindow('Evaluacion Tiempo Real', cv2.WINDOW_NORMAL)
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame = cv2.flip(frame, 1)
                h, w = frame.shape[:2]
                
                # ROI
                cv2.rectangle(frame, (roi_x, roi_y), 
                            (roi_x + roi_size, roi_y + roi_size), 
                            (0, 255, 0), 2)
                
                # Predecir
                letra, confianza, roi = self.predictor.predecir_con_roi(
                    frame, roi_x, roi_y, roi_size, roi_size
                )
                
                # Mostrar resultado
                if letra:
                    cv2.putText(frame, f"Letra: {letra}", (w - 300, 80), 
                               cv2.FONT_HERSHEY_DUPLEX, 1.2, (0, 255, 0), 2)
                    cv2.putText(frame, f"Confianza: {confianza:.1%}", (w - 300, 130), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                else:
                    cv2.putText(frame, "Sin deteccion", (w - 300, 80), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                
                cv2.putText(frame, "Evaluacion en Tiempo Real", (20, 40), 
                           cv2.FONT_HERSHEY_DUPLEX, 0.8, (0, 255, 255), 2)
                cv2.putText(frame, "Q/ESC: Salir", (20, h - 20), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
                
                cv2.imshow('Evaluacion Tiempo Real', frame)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == 27:
                    break
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
    
    def ejecutar_evaluacion_completa(self):
        """Ejecuta evaluacion completa"""
        # Evaluar en test set
        test_gen = self.evaluar_test_set()
        
        # Matriz de confusion
        y_true, y_pred = self.generar_matriz_confusion(test_gen)
        
        # Reporte
        self.generar_reporte(y_true, y_pred)
        
        # Preguntar si quiere prueba en tiempo real
        print("\n¿Deseas probar el modelo en tiempo real? (s/n): ", end='')
        respuesta = input().lower()
        if respuesta == 's':
            self.prueba_tiempo_real()

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Evaluar modelo CNN')
    parser.add_argument('--modelo', type=str, 
                       default='modelo/entrenamiento/modelo_entrenado.h5',
                       help='Ruta al modelo')
    parser.add_argument('--test-dir', type=str, 
                       default='modelo/dataset/test',
                       help='Directorio de test')
    parser.add_argument('--tiempo-real', action='store_true',
                       help='Solo ejecutar prueba en tiempo real')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("EVALUACION DE MODELO CNN - LENGUA DE SENAS")
    print("=" * 60)
    
    evaluador = EvaluadorModelo(
        modelo_path=args.modelo,
        test_dir=args.test_dir
    )
    
    if args.tiempo_real:
        evaluador.prueba_tiempo_real()
    else:
        evaluador.ejecutar_evaluacion_completa()

if __name__ == "__main__":
    main()
