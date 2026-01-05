import cv2
import numpy as np
import time
import fcntl
import sys
import os

# Clase principal
#No agregar acentos en la propia page, ya que la aplicación no lo procesa
class InterpretadorLenguaSenas:
    def __init__(self):
        self.cap = None  # Cámara
        self.modelo = None  # Modelo ML (si lo tienes)
        self.fullscreen = False  # Estado de pantalla completa
        self.window_name = 'Interpretador Lengua de Señas'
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
        """Abre la cámara UNA sola vez con configuración HD"""
        if self.cap is not None:
            print("⚠️  Cámara ya abierta")
            return
            
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise Exception("❌ No se pudo abrir la cámara")
        
        # Configuración HD mejorada
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        # Configuraciones adicionales para mejor calidad
        self.cap.set(cv2.CAP_PROP_AUTOFOCUS, 1)
        self.cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 1)
        
        # Verificar resolución real obtenida
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        print(f"✅ Camara iniciada en {width}x{height}")
        
    def toggle_fullscreen(self):
        """Alterna entre modo pantalla completa y ventana normal"""
        self.fullscreen = not self.fullscreen
        if self.fullscreen:
            cv2.setWindowProperty(self.window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        else:
            cv2.setWindowProperty(self.window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_NORMAL)
    

    
    def dibujar_texto_con_fondo(self, frame, texto, posicion, fuente, escala, color, grosor, color_fondo=(0, 0, 0), alpha=0.6):
        """Dibuja texto con fondo semi-transparente para mejor legibilidad"""
        # Obtener tamaño del texto
        (ancho_texto, alto_texto), baseline = cv2.getTextSize(texto, fuente, escala, grosor)
        
        x, y = posicion
        padding = 8
        
        # Crear overlay para transparencia
        overlay = frame.copy()
        
        # Dibujar rectángulo de fondo
        cv2.rectangle(overlay, 
                     (x - padding, y - alto_texto - padding),
                     (x + ancho_texto + padding, y + baseline + padding),
                     color_fondo, -1)
        
        # Aplicar transparencia
        cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
        
        # Dibujar texto
        cv2.putText(frame, texto, (x, y), fuente, escala, color, grosor, cv2.LINE_AA)
        
        return frame
        
    def dibujar_interfaz(self, frame):
        """Dibuja la interfaz simplificada en pantalla"""
        h, w = frame.shape[:2]
        
        # Título principal (más pequeño)
        titulo = "Interpretador de Lengua de Senas"
        self.dibujar_texto_con_fondo(frame, titulo, (20, 35), 
                                     cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        # Estado de la cámara
        estado = "Cámara Activa"
        self.dibujar_texto_con_fondo(frame, estado, (20, 70), 
                                     cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        
        # Resolución (movida a la izquierda)
        resolucion = f"{w}x{h}"
        self.dibujar_texto_con_fondo(frame, resolucion, (20, 105), 
                                     cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Instrucciones en la parte inferior
        instrucciones = [
            "Q/ESC: Salir",
            "F: Pantalla Completa"
        ]
        
        y_offset = h - 80
        for i, instruccion in enumerate(instrucciones):
            self.dibujar_texto_con_fondo(frame, instruccion, (20, y_offset + i * 35), 
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1,
                                        color_fondo=(40, 40, 40), alpha=0.7)
        
        # Indicador de modo pantalla completa
        if self.fullscreen:
            modo = "Modo: Pantalla Completa"
            self.dibujar_texto_con_fondo(frame, modo, (w - 350, h - 30), 
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
        
        return frame
        
    def ejecutar(self):
        """Bucle principal - ejecuta la aplicación"""
        print("Interpretador de Lengua de Señas")
        print("Presione 'Q' o 'ESC' para salir")
        print("Presione 'F' para pantalla completa")
        
        # Crear ventana con capacidad de redimensionar
        cv2.namedWindow(self.window_name, cv2.WINDOW_NORMAL)
        
        try:
            while self.cap.isOpened():
                # 1. Leer frame de la cámara
                ret, frame = self.cap.read()
                if not ret:
                    print("❌ Error al leer frame")
                    break
                
                # 2. Voltear horizontalmente (como espejo)
                frame = cv2.flip(frame, 1)
                
                # 3. Dibujar interfaz simplificada
                frame = self.dibujar_interfaz(frame)
                
                # 5. Mostrar ventana
                cv2.imshow(self.window_name, frame)
                
                # 6. Controlar teclas
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q') or key == 27:  # 'q' o ESC
                    print("\n👋 Saliendo...")
                    break
                elif key == ord('f'):  # 'f' para fullscreen
                    self.toggle_fullscreen()
                    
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