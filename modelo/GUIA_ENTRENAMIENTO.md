# Guía de Entrenamiento del Modelo CNN

Esta guía te ayudará a entrenar tu propio modelo de reconocimiento de lengua de señas desde cero.

## 📋 Requisitos Previos

```bash
pip install tensorflow opencv-python numpy matplotlib seaborn scikit-learn
```

## 🎯 Proceso Completo

### Paso 1: Capturar Dataset

El primer paso es recolectar imágenes de cada letra del alfabeto.

```bash
cd /home/jotape/WorkSpace/ESP32-lenguajeDeSe-as
python3 modelo/capturar_dataset.py
```

**Instrucciones de captura:**

1. Presiona una letra (A-Z) para seleccionarla
2. Coloca tu mano en el cuadro verde (ROI)
3. Presiona **ESPACIO** para iniciar captura automática
4. El sistema capturará imágenes automáticamente
5. Presiona **ESPACIO** nuevamente para detener
6. Presiona **N** para pasar a la siguiente letra
7. Presiona **S** para guardar una imagen manualmente

**Recomendaciones:**
- Captura mínimo **500 imágenes por letra**
- Varía la posición de la mano
- Cambia el ángulo y orientación
- Usa diferentes fondos
- Varía la iluminación
- Usa ambas manos si es posible

**Estructura creada:**
```
modelo/dataset/
├── train/
│   ├── A/
│   ├── B/
│   └── ... (hasta Z)
└── test/
    ├── A/
    ├── B/
    └── ... (hasta Z)
```

---

### Paso 2: Entrenar el Modelo

Una vez que tengas suficientes imágenes, entrena el modelo.

#### Opción 1: Modelo Simple (Rápido, para pruebas)

```bash
python3 modelo/entrenar_modelo.py --modelo simple --epochs 30
```

#### Opción 2: Modelo Profundo (Mejor precisión)

```bash
python3 modelo/entrenar_modelo.py --modelo profunda --epochs 50
```

#### Opción 3: Transfer Learning (Recomendado)

```bash
python3 modelo/entrenar_modelo.py --modelo transfer --epochs 40
```

**Parámetros disponibles:**
- `--modelo`: Tipo de arquitectura (`simple`, `profunda`, `transfer`)
- `--epochs`: Número de épocas (default: 50)
- `--batch-size`: Tamaño del batch (default: 32)
- `--lr`: Learning rate (default: 0.001)
- `--dataset`: Ruta al dataset (default: modelo/dataset)

**Durante el entrenamiento:**
- Se guardará el mejor modelo en `modelo/entrenamiento/mejor_modelo.h5`
- Se aplicará early stopping si no mejora
- Se reducirá el learning rate automáticamente
- Al finalizar se guardará `modelo/entrenamiento/modelo_entrenado.h5`

**Salida esperada:**
- Archivo: `modelo/entrenamiento/modelo_entrenado.h5`
- Gráficas: `modelo/entrenamiento/training_history.png`

---

### Paso 3: Evaluar el Modelo

Evalúa el rendimiento del modelo entrenado.

```bash
python3 modelo/evaluar_modelo.py
```

**Esto generará:**
- Métricas de accuracy, precision, recall
- Matriz de confusión: `modelo/entrenamiento/confusion_matrix.png`
- Reporte detallado: `modelo/entrenamiento/classification_report.txt`

**Solo prueba en tiempo real:**
```bash
python3 modelo/evaluar_modelo.py --tiempo-real
```

---

### Paso 4: Usar el Modelo

Una vez entrenado y evaluado, usa el modelo en la aplicación principal.

```bash
python3 app2.py
```

La aplicación:
1. Cargará el modelo automáticamente
2. Procesará video en tiempo real
3. Enviará predicciones al ESP32
4. Mostrará resultados en pantalla OLED

---

## 📊 Interpretación de Resultados

### Accuracy (Precisión)
- **> 90%**: Excelente
- **80-90%**: Bueno
- **70-80%**: Aceptable, considera más datos
- **< 70%**: Insuficiente, necesitas más datos o mejor modelo

### Matriz de Confusión
- Diagonal principal: Predicciones correctas
- Fuera de diagonal: Confusiones entre letras
- Identifica qué letras se confunden más

### Overfitting
Si `train_accuracy >> val_accuracy`:
- Aumenta dropout
- Reduce complejidad del modelo
- Aumenta data augmentation
- Captura más datos

---

## 🔧 Solución de Problemas

### Modelo no mejora
- Aumenta el número de épocas
- Prueba otro tipo de modelo
- Verifica que el dataset esté balanceado
- Aumenta el learning rate

### Accuracy muy bajo
- Captura más imágenes (>500 por letra)
- Mejora la calidad de las imágenes
- Asegúrate de que el ROI sea consistente
- Verifica que las etiquetas sean correctas

### Overfitting
- Aumenta dropout en el modelo
- Reduce el número de capas
- Aumenta data augmentation
- Captura más datos variados

### Modelo muy lento
- Usa modelo `simple` en lugar de `profunda`
- Reduce el tamaño de entrada
- Usa transfer learning con MobileNetV2

---

## 📈 Mejores Prácticas

1. **Dataset balanceado**: Igual número de imágenes por letra
2. **Variedad**: Diferentes posiciones, ángulos, fondos
3. **Calidad**: Imágenes claras y bien iluminadas
4. **Consistencia**: Usa el mismo ROI para captura y predicción
5. **Validación**: Siempre evalúa en un test set separado
6. **Iteración**: Entrena, evalúa, mejora, repite

---

## 🎓 Arquitecturas Disponibles

### CNN Simple
- **Parámetros**: ~500K
- **Velocidad**: Muy rápida
- **Precisión**: Buena para datasets pequeños
- **Uso**: Pruebas rápidas, prototipos

### CNN Profunda
- **Parámetros**: ~2M
- **Velocidad**: Media
- **Precisión**: Excelente para datasets grandes
- **Uso**: Producción con buen dataset

### Transfer Learning (MobileNetV2)
- **Parámetros**: ~3M
- **Velocidad**: Rápida
- **Precisión**: Excelente con pocos datos
- **Uso**: Recomendado para la mayoría de casos

---

## 📝 Ejemplo Completo

```bash
# 1. Capturar dataset (500+ imágenes por letra)
python3 modelo/capturar_dataset.py

# 2. Entrenar modelo con transfer learning
python3 modelo/entrenar_modelo.py --modelo transfer --epochs 40

# 3. Evaluar modelo
python3 modelo/evaluar_modelo.py

# 4. Usar en aplicación
python3 app2.py
```

---

## 🎯 Checklist de Entrenamiento

- [ ] Capturadas >500 imágenes por letra
- [ ] Dataset balanceado (similar cantidad por letra)
- [ ] Modelo entrenado con >80% accuracy
- [ ] Evaluado en test set
- [ ] Matriz de confusión revisada
- [ ] Probado en tiempo real
- [ ] Integrado con ESP32
- [ ] Funcionando correctamente

---

## 💡 Consejos Finales

1. **Paciencia**: Capturar un buen dataset toma tiempo
2. **Calidad > Cantidad**: Mejor 500 buenas imágenes que 1000 malas
3. **Experimenta**: Prueba diferentes arquitecturas
4. **Monitorea**: Revisa las gráficas de entrenamiento
5. **Itera**: Siempre hay espacio para mejorar
