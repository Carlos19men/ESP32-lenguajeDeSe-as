# utils/config.py
class Config:
    # Configuración de cámara
    CAMERA_WIDTH = 640
    CAMERA_HEIGHT = 480
    CAMERA_FPS = 30
    
    # Configuración de ROI (Región de Interés)
    ROI_X = 50
    ROI_Y = 50
    ROI_SIZE = 250
    
    # Configuración del modelo
    MODEL_INPUT_SIZE = (224, 224)
    MODEL_PATH = "modelo/modelo_entrenado.h5"
    
    # Clases (ajustar según tu dataset)
    CLASES = [
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
        'K', 'L', 'M', 'N', 'Ñ', 'O', 'P', 'Q', 'R', 'S',
        'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
   ]