# utils/config.py
class Config:
    # Configuracion de camara
    CAMERA_WIDTH = 1280
    CAMERA_HEIGHT = 720
    CAMERA_FPS = 30
    
    # Configuracion de ROI (Region de Interes)
    ROI_X = 50
    ROI_Y = 50
    ROI_SIZE = 300
    
    # Configuracion del modelo
    MODEL_INPUT_SIZE = (224, 224)
    MODEL_PATH = "modelo/entrenamiento/modelo_entrenado.h5"
    UMBRAL_CONFIANZA = 0.75  # Confianza minima para aceptar prediccion
    
    # Comunicacion Serial
    SERIAL_BAUDRATE = 115200
    SERIAL_PORT = None  # None para auto-deteccion
    SERIAL_INTERVALO = 0.5  # Segundos entre envios
    
    # Clases (ajustar segun tu dataset)
    CLASES = [
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
        'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S',
        'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
        'del', 'nothing', 'space'  # Clases adicionales del dataset ASL
    ]