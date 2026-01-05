# Sistema de Reconocimiento de Lengua de Señas

Sistema completo de reconocimiento de lengua de señas usando CNN que envía las predicciones a un ESP32 con pantalla OLED.

## 🎯 Arquitectura del Sistema

```
Cámara → Modelo CNN → Puerto Serial → ESP32 → Pantalla OLED
```

## 📋 Componentes

### Python (Computadora)

1. **app2.py** - Aplicación principal
2. **ultis/modelo_predictor.py** - Predictor CNN
3. **ultis/serial_comm.py** - Comunicación serial
4. **ultis/config.py** - Configuración
5. **ultis/procesamiento.py** - Procesamiento de imágenes

### Arduino (ESP32)

1. **esp32_oled_display.ino** - Código para ESP32 con OLED

## 🚀 Instalación

### Requisitos Python

```bash
pip install -r requirements.txt
```

### Requisitos Arduino

Instalar las siguientes librerías desde el Library Manager:
- Adafruit SSD1306
- Adafruit GFX Library

## 🔧 Configuración

### Hardware ESP32

Conectar pantalla OLED SSD1306 (I2C):
- **SDA** → GPIO 21
- **SCL** → GPIO 22
- **VCC** → 3.3V
- **GND** → GND

### Cargar Código al ESP32

1. Abrir `esp32_oled_display/esp32_oled_display.ino` en Arduino IDE
2. Seleccionar placa: ESP32 Dev Module
3. Seleccionar puerto COM correcto
4. Cargar el código

### Configurar Python

Editar `ultis/config.py` si es necesario:
- `MODEL_PATH`: Ruta al modelo entrenado
- `SERIAL_BAUDRATE`: 115200 (debe coincidir con ESP32)
- `UMBRAL_CONFIANZA`: Confianza mínima para predicciones (0.75)

## ▶️ Uso

### 1. Conectar ESP32

Conectar el ESP32 a la computadora vía USB.

### 2. Ejecutar Aplicación

```bash
cd /home/jotape/WorkSpace/ESP32-lenguajeDeSe-as
python3 app2.py
```

### 3. Modos de Operación

**Modo completo** (con modelo y serial):
```bash
python3 app2.py
```

**Solo cámara** (sin modelo ni serial):
```python
# En app2.py, modificar:
app = InterpretadorLenguaSenas(usar_modelo=False, usar_serial=False)
```

## ⌨️ Controles

| Tecla | Acción |
|-------|--------|
| **Q** o **ESC** | Salir |
| **F** | Pantalla completa |
| **R** | Mostrar/ocultar ROI |

## 📊 Interfaz

La aplicación muestra:
- **Título**: Nombre del sistema
- **Estado Modelo**: ON/OFF
- **Estado ESP32**: ON/OFF (conexión serial)
- **ROI**: Cuadro verde para detección de mano
- **Predicción**: Letra detectada con confianza
- **Instrucciones**: Controles disponibles

## 🔍 Flujo de Datos

1. **Captura**: Cámara captura frame en HD (1280x720)
2. **ROI**: Extrae región de interés (300x300)
3. **Preprocesamiento**: Redimensiona a 224x224 y normaliza
4. **Inferencia**: Modelo CNN predice letra
5. **Filtrado**: Solo acepta si confianza > 75%
6. **Serial**: Envía carácter al ESP32
7. **Display**: ESP32 muestra en OLED

## 🛠️ Solución de Problemas

### Modelo no carga

- Verificar que existe `modelo/entrenamiento/modelo_entrenado.h5`
- Verificar que TensorFlow está instalado
- La aplicación continuará sin modelo si falla

### ESP32 no conecta

- Verificar que el ESP32 está conectado
- Verificar puerto COM en administrador de dispositivos
- Instalar drivers CH340 o CP210x si es necesario
- La aplicación continuará sin serial si falla

### Pantalla OLED no funciona

- Verificar conexiones I2C
- Verificar dirección I2C (0x3C o 0x3D)
- Probar con I2C scanner

## 📝 Notas

- El sistema detecta automáticamente el puerto del ESP32
- Las predicciones se envían con un intervalo mínimo de 0.5s
- No se envía la misma letra repetidamente
- El ROI puede ocultarse con la tecla 'R'

## 🎓 Modelo CNN

El modelo debe estar entrenado con:
- **Input**: 224x224x3 (RGB)
- **Output**: 27 clases (A-Z)
- **Formato**: Keras .h5

## 📦 Estructura del Proyecto

```
ESP32-lenguajeDeSe-as/
├── app2.py                      # Aplicación principal
├── requirements.txt             # Dependencias Python
├── ultis/
│   ├── config.py               # Configuración
│   ├── modelo_predictor.py     # Predictor CNN
│   ├── serial_comm.py          # Comunicación serial
│   └── procesamiento.py        # Procesamiento de imágenes
├── modelo/
│   └── entrenamiento/
│       └── modelo_entrenado.h5 # Modelo CNN
└── esp32_oled_display/
    └── esp32_oled_display.ino  # Código Arduino
```
