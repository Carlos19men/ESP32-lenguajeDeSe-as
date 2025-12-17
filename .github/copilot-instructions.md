# Copilot Instructions for ESP32-lenguajeDeSe-as

## Arquitectura general
- El proyecto es una aplicación de interpretación de lengua de señas usando visión por computadora y un modelo de ML.
- El flujo principal está en `app.py`, que gestiona la cámara, el preprocesamiento de imágenes, la predicción y la visualización.
- El preprocesamiento de imágenes y utilidades están en `ultis/procesamiento.py`.
- La configuración centralizada está en `ultis/config.py`.
- El modelo entrenado se almacena en `modelo/modelo_entrenado.h5`.

## Flujos y comandos clave
- Ejecuta la app principal con: `python app.py`.
- El modelo se carga (simulado por defecto) en la clase `InterpretadorLenguaSenas`. Para usar un modelo real, descomenta y ajusta la carga en `cargar_modelo()`.
- El preprocesamiento de imágenes sigue el patrón: extraer ROI → aplicar filtros → normalizar.
- Para modificar la región de interés (ROI), ajusta los parámetros en `ultis/config.py` o en el método correspondiente de `app.py`.

## Convenciones y patrones
- Utiliza OpenCV para captura y procesamiento de imágenes.
- El preprocesamiento y normalización de imágenes debe ser consistente con el tamaño de entrada del modelo (`224x224` por defecto).
- Las clases de salida del modelo deben coincidir con la lista `CLASES` en `ultis/config.py`.
- Los nombres de los métodos y variables son descriptivos y en español.
- Los módulos utilitarios se agrupan bajo `ultis/`.

## Dependencias
- Las dependencias principales están en `requirements.txt`: `opencv-python`, `numpy`, `tensorflow` (o `pytorch`), `mediapipe`, `argparse`.
- Instala dependencias con: `pip install -r requirements.txt`.

## Ejemplo de integración de modelo
- Para usar un modelo real, importa y usa la función de carga en `app.py`:
  ```python
  from tensorflow.keras.models import load_model
  self.modelo = load_model('modelo/modelo_entrenado.h5')
  prediccion = self.modelo.predict(frame_procesado)
  ```

## Buenas prácticas específicas
- Libera siempre los recursos de la cámara y ventanas con `liberar_recursos()`.
- Usa la función `dibujar_resultados` para mostrar predicciones y feedback visual.
- Si agregas nuevas clases de señas, actualiza la lista en `ultis/config.py` y reentrena el modelo.

## Archivos clave
- `app.py`: flujo principal y lógica de la app
- `ultis/procesamiento.py`: utilidades de procesamiento de imagen
- `ultis/config.py`: configuración centralizada
- `modelo/modelo_entrenado.h5`: modelo de ML entrenado
- `requirements.txt`: dependencias

---

Ajusta estas instrucciones si cambian los flujos principales o la arquitectura. Para dudas, revisa los comentarios en los archivos fuente.