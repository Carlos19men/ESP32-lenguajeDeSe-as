import cv2
import numpy as np
import time
import fcntl
import sys
import os

class InterpretadorLenguaSenas:
    def __init__(self):
        self.cap = None  # Cámara
        self.modelo = None  # Modelo ML (si lo tienes)
        self.inicializar()  # Inicializa TODO aquí
        
    def inicializar(self):
        """Inicializa todos los recursos UNA sola vez"""
        if self.cap is not None:
            print("⚠️  Ya está inicializado")
            return
            
        print("🔄 Inicializando...")
        self.cargar_modelo()
        self.iniciar_camara()
        
    def cargar_modelo(self):
        """Carga el modelo de ML (simulado por ahora)"""
        print("✅ Modelo cargado (simulación)")
        # Para cargar un modelo real:
        # import tensorflow as tf
        # self.modelo = tf.keras.models.load_model('modelo.h5')
        
    def iniciar_camara(self):
        """Abre la cámara UNA sola vez"""
        if self.cap is not None:
            print("⚠️  Cámara ya abierta")
            return
            
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise Exception("❌ No se pudo abrir la cámara")
            
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        print("✅ Cámara iniciada")
        
    def procesar_frame(self, frame):
        """Procesa un frame (aquí va tu lógica)"""
        # 1. Extraer ROI (mano)
        roi = frame[50:300, 50:300]  # Área fija
        
        # 2. Preprocesar para modelo
        if roi.size > 0:
            # Redimensionar
            roi_procesado = cv2.resize(roi, (224, 224))
            # Normalizar
            roi_procesado = roi_procesado.astype('float32') / 255.0
            
            # 3. Aquí iría la predicción con el modelo
            # seña = self.modelo.predict(np.expand_dims(roi_procesado, axis=0))
            
            # 4. Simulación
            seña_predicha = "A"
            confianza = 0.95
            
            return seña_predicha, confianza, roi
            
        return None, 0.0, None
        
    def dibujar_interfaz(self, frame, seña=None, confianza=0.0, roi=None):
        """Dibuja la interfaz en pantalla"""
        # Rectángulo para ROI
        cv2.rectangle(frame, (50, 50), (300, 300), (0, 255, 0), 2)
        cv2.putText(frame, "ROI Mano", (50, 40), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Resultados de predicción
        if seña:
            texto = f"Seña: {seña}"
            cv2.putText(frame, texto, (350, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            conf_texto = f"Confianza: {confianza:.2%}"
            cv2.putText(frame, conf_texto, (350, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        else:
            cv2.putText(frame, "Coloca la mano en el cuadro verde", (350, 50),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # Instrucciones
        cv2.putText(frame, "Q: Salir  |  S: Guardar ejemplo", (10, 460),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return frame
        
    def ejecutar(self):
        """Bucle principal - ejecuta la aplicación"""
        print("🚀 Iniciando interpretación de lengua de señas...")
        print("📌 Presione 'q' para salir")
        print("📌 Presione 's' para guardar un ejemplo")
        
        try:
            while self.cap.isOpened():
                # 1. Leer frame de la cámara
                ret, frame = self.cap.read()
                if not ret:
                    print("❌ Error al leer frame")
                    break
                
                # 2. Voltear horizontalmente (como espejo)
                frame = cv2.flip(frame, 1)
                
                # 3. Procesar frame
                seña, confianza, roi = self.procesar_frame(frame)
                
                # 4. Dibujar interfaz
                frame = self.dibujar_interfaz(frame, seña, confianza, roi)
                
                # 5. Mostrar ventanas
                cv2.imshow('Interpretador Lengua de Senas', frame)
                
                # if roi is not None:
                #     cv2.imshow('ROI - Mano', roi)
                
                # 6. Controlar teclas
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    print("\n👋 Saliendo...")
                    break
                elif key == ord('s') and roi is not None:
                    # Guardar ejemplo para entrenamiento
                    timestamp = time.strftime("%Y%m%d_%H%M%S")
                    cv2.imwrite(f"ejemplo_{timestamp}.jpg", roi)
                    print(f"💾 Ejemplo guardado: ejemplo_{timestamp}.jpg")
                    
        except KeyboardInterrupt:
            print("\n⚠️  Interrumpido por el usuario")
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            self.liberar_recursos()
            
    def liberar_recursos(self):
        """Libera todos los recursos al final"""
        if self.cap and self.cap.isOpened():
            self.cap.release()
            print("✅ Cámara liberada")
            
        cv2.destroyAllWindows()
        print("✅ Recursos liberados")

# PUNTO DE ENTRADA - SOLO EJECUTAR ESTO
if __name__ == "__main__":
    print("=" * 50)
    print("    INTERPRETADOR DE LENGUA DE SEÑAS")
    print("=" * 50)

    # Bloqueo de archivo para asegurar una sola instancia
    lock_file_path = "/tmp/lenguaje_senas_app2.lock"
    try:
        lock_file = open(lock_file_path, 'w')
        # Intentar adquirir un bloqueo exclusivo y no bloqueante
        fcntl.lockf(lock_file, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except IOError:
        print("⚠️  La aplicación ya se está ejecutando en otro proceso.")
        print("❌ Cerrando esta instancia para evitar conflictos.")
        sys.exit(1)
    
    try:
        # 1. Crear la aplicación
        app = InterpretadorLenguaSenas()
        
        # 2. Ejecutar el bucle principal
        app.ejecutar()
        
    except Exception as e:
        print(f"❌ Error al iniciar: {e}")
    finally:
        # Liberar el bloqueo al salir
        if 'lock_file' in locals():
            fcntl.lockf(lock_file, fcntl.LOCK_UN)
            lock_file.close()