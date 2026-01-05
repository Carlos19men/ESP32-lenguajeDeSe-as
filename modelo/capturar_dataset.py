"""
Script para capturar dataset de lengua de senas
Captura imagenes desde la camara y las organiza por letra
"""

import cv2
import os
import sys
import time
import numpy as np

# Agregar path para importar config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ultis.config import Config

class CapturadorDataset:
    def __init__(self, dataset_dir="modelo/dataset"):
        self.dataset_dir = dataset_dir
        self.train_dir = os.path.join(dataset_dir, "train")
        self.test_dir = os.path.join(dataset_dir, "test")
        self.cap = None
        self.letra_actual = None
        self.contador = 0
        self.modo_captura = False
        self.test_split = 0.2  # 20% para test
        
        # ROI para captura
        self.roi_x = Config.ROI_X
        self.roi_y = Config.ROI_Y
        self.roi_size = Config.ROI_SIZE
        
        self.crear_estructura_directorios()
        
    def crear_estructura_directorios(self):
        """Crea la estructura de directorios para el dataset"""
        for letra in Config.CLASES:
            # Directorio de entrenamiento
            train_path = os.path.join(self.train_dir, letra)
            os.makedirs(train_path, exist_ok=True)
            
            # Directorio de test
            test_path = os.path.join(self.test_dir, letra)
            os.makedirs(test_path, exist_ok=True)
        
        print(f"✅ Estructura de directorios creada en: {self.dataset_dir}")
    
    def contar_imagenes(self, letra):
        """Cuenta cuantas imagenes hay para una letra"""
        train_path = os.path.join(self.train_dir, letra)
        test_path = os.path.join(self.test_dir, letra)
        
        train_count = len([f for f in os.listdir(train_path) if f.endswith('.jpg')])
        test_count = len([f for f in os.listdir(test_path) if f.endswith('.jpg')])
        
        return train_count, test_count
    
    def iniciar_camara(self):
        """Inicia la camara"""
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        if not self.cap.isOpened():
            raise Exception("No se pudo abrir la camara")
        
        print("✅ Camara iniciada")
    
    def guardar_imagen(self, roi):
        """Guarda una imagen en el directorio correspondiente"""
        if self.letra_actual is None:
            return
        
        # Decidir si va a train o test
        train_count, test_count = self.contar_imagenes(self.letra_actual)
        total = train_count + test_count
        
        # Usar split para decidir
        if total == 0 or (test_count / (total + 1)) < self.test_split:
            # Guardar en test ocasionalmente
            if np.random.random() < self.test_split:
                save_dir = os.path.join(self.test_dir, self.letra_actual)
                tipo = "test"
            else:
                save_dir = os.path.join(self.train_dir, self.letra_actual)
                tipo = "train"
        else:
            save_dir = os.path.join(self.train_dir, self.letra_actual)
            tipo = "train"
        
        # Generar nombre de archivo
        timestamp = int(time.time() * 1000)
        filename = f"{self.letra_actual}_{timestamp}.jpg"
        filepath = os.path.join(save_dir, filename)
        
        # Guardar
        cv2.imwrite(filepath, roi)
        self.contador += 1
        
        print(f"💾 Guardada: {filename} ({tipo}) - Total: {self.contador}")
    
    def dibujar_interfaz(self, frame):
        """Dibuja la interfaz de captura"""
        h, w = frame.shape[:2]
        
        # ROI
        cv2.rectangle(frame, (self.roi_x, self.roi_y), 
                     (self.roi_x + self.roi_size, self.roi_y + self.roi_size), 
                     (0, 255, 0) if self.modo_captura else (255, 0, 0), 3)
        
        # Titulo
        titulo = "CAPTURA DE DATASET - LENGUA DE SENAS"
        cv2.putText(frame, titulo, (20, 40), 
                   cv2.FONT_HERSHEY_DUPLEX, 0.8, (0, 255, 255), 2)
        
        # Letra actual
        if self.letra_actual:
            letra_texto = f"Letra: {self.letra_actual}"
            cv2.putText(frame, letra_texto, (20, 90), 
                       cv2.FONT_HERSHEY_DUPLEX, 1.5, (0, 255, 0), 3)
            
            # Contador
            train_count, test_count = self.contar_imagenes(self.letra_actual)
            total = train_count + test_count
            contador_texto = f"Imagenes: {total} (Train: {train_count}, Test: {test_count})"
            cv2.putText(frame, contador_texto, (20, 140), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        else:
            cv2.putText(frame, "Presiona una letra (A-Z)", (20, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        # Estado de captura
        if self.modo_captura:
            cv2.putText(frame, "CAPTURANDO...", (w - 250, 50), 
                       cv2.FONT_HERSHEY_DUPLEX, 0.8, (0, 0, 255), 2)
        
        # Instrucciones
        instrucciones = [
            "INSTRUCCIONES:",
            "A-Z: Seleccionar letra",
            "ESPACIO: Iniciar/Detener captura",
            "S: Guardar imagen manual",
            "N: Siguiente letra",
            "Q/ESC: Salir"
        ]
        
        y_offset = h - 200
        for i, inst in enumerate(instrucciones):
            cv2.putText(frame, inst, (20, y_offset + i * 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Estadisticas generales
        total_imagenes = sum([self.contar_imagenes(l)[0] + self.contar_imagenes(l)[1] 
                             for l in Config.CLASES])
        cv2.putText(frame, f"Total Dataset: {total_imagenes}", (w - 300, h - 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        return frame
    
    def ejecutar(self):
        """Bucle principal de captura"""
        print("=" * 60)
        print("CAPTURADOR DE DATASET - LENGUA DE SENAS")
        print("=" * 60)
        print("\nInstrucciones:")
        print("  - Presiona A-Z para seleccionar la letra a capturar")
        print("  - Presiona ESPACIO para iniciar/detener captura automatica")
        print("  - Presiona S para guardar una imagen manualmente")
        print("  - Presiona N para pasar a la siguiente letra")
        print("  - Presiona Q o ESC para salir")
        print("\nRecomendacion: Captura al menos 500 imagenes por letra")
        print("Varia la posicion, angulo y fondo de la mano\n")
        
        self.iniciar_camara()
        
        cv2.namedWindow('Captura Dataset', cv2.WINDOW_NORMAL)
        
        frame_count = 0
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    break
                
                frame = cv2.flip(frame, 1)
                
                # Extraer ROI
                roi = frame[self.roi_y:self.roi_y + self.roi_size, 
                           self.roi_x:self.roi_x + self.roi_size]
                
                # Captura automatica
                if self.modo_captura and frame_count % 10 == 0:  # Cada 10 frames
                    if roi.size > 0:
                        self.guardar_imagen(roi)
                
                frame_count += 1
                
                # Dibujar interfaz
                frame = self.dibujar_interfaz(frame)
                
                cv2.imshow('Captura Dataset', frame)
                
                # Controles
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q') or key == 27:  # Q o ESC
                    break
                elif key == ord(' '):  # ESPACIO - toggle captura
                    self.modo_captura = not self.modo_captura
                    print(f"Modo captura: {'ON' if self.modo_captura else 'OFF'}")
                elif key == ord('s'):  # S - guardar manual
                    if roi.size > 0 and self.letra_actual:
                        self.guardar_imagen(roi)
                elif key == ord('n'):  # N - siguiente letra
                    if self.letra_actual:
                        idx = Config.CLASES.index(self.letra_actual)
                        if idx < len(Config.CLASES) - 1:
                            self.letra_actual = Config.CLASES[idx + 1]
                            print(f"Letra cambiada a: {self.letra_actual}")
                        else:
                            print("Ya estas en la ultima letra")
                elif chr(key).upper() in Config.CLASES:  # A-Z
                    self.letra_actual = chr(key).upper()
                    self.contador = 0
                    self.modo_captura = False
                    print(f"Letra seleccionada: {self.letra_actual}")
        
        except KeyboardInterrupt:
            print("\nInterrumpido por el usuario")
        finally:
            self.cap.release()
            cv2.destroyAllWindows()
            print("\n✅ Captura finalizada")
            self.mostrar_estadisticas()
    
    def mostrar_estadisticas(self):
        """Muestra estadisticas del dataset capturado"""
        print("\n" + "=" * 60)
        print("ESTADISTICAS DEL DATASET")
        print("=" * 60)
        
        for letra in Config.CLASES:
            train_count, test_count = self.contar_imagenes(letra)
            total = train_count + test_count
            print(f"{letra}: {total:4d} imagenes (Train: {train_count:4d}, Test: {test_count:4d})")
        
        total_train = sum([self.contar_imagenes(l)[0] for l in Config.CLASES])
        total_test = sum([self.contar_imagenes(l)[1] for l in Config.CLASES])
        total = total_train + total_test
        
        print("=" * 60)
        print(f"TOTAL: {total} imagenes (Train: {total_train}, Test: {total_test})")
        print("=" * 60)

if __name__ == "__main__":
    capturador = CapturadorDataset()
    capturador.ejecutar()
