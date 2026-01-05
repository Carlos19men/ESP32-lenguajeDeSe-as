# Guía Rápida: Descargar Dataset Público

## 🚀 Opción Recomendada: Kaggle ASL Alphabet

Este es el dataset más completo y fácil de usar.

### Paso 1: Instalar Kaggle CLI

```bash
pip install kaggle
```

### Paso 2: Configurar API Key

1. Ve a https://www.kaggle.com/settings
2. Scroll hasta "API" → Click **"Create New Token"**
3. Se descargará `kaggle.json`
4. Muévelo a la ubicación correcta:

```bash
mkdir -p ~/.kaggle
mv ~/Downloads/kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json
```

### Paso 3: Descargar Dataset

```bash
cd /home/jotape/WorkSpace/ESP32-lenguajeDeSe-as

# Descargar ASL Alphabet (87,000 imágenes, 29 clases)
kaggle datasets download -d grassknoted/asl-alphabet

# Descomprimir
unzip asl-alphabet.zip -d modelo/dataset_descargado
```

### Paso 4: Organizar Dataset

```bash
python3 modelo/descargar_dataset.py --opcion 2 --zip asl-alphabet.zip
```

Esto organizará automáticamente el dataset en:
```
modelo/dataset/
├── train/ (80%)
└── test/ (20%)
```

### Paso 5: Entrenar

```bash
python3 modelo/entrenar_modelo.py --modelo transfer --epochs 40
```

---

## 📊 Datasets Disponibles

### 1. ASL Alphabet (Recomendado)
- **URL**: https://www.kaggle.com/datasets/grassknoted/asl-alphabet
- **Clases**: 29 (A-Z + SPACE + DELETE + NOTHING)
- **Imágenes**: ~87,000 (3,000 por clase)
- **Resolución**: 200x200 RGB
- **Tamaño**: ~1.1 GB

**Comando:**
```bash
kaggle datasets download -d grassknoted/asl-alphabet
```

### 2. Sign Language MNIST
- **URL**: https://www.kaggle.com/datasets/datamunge/sign-language-mnist
- **Clases**: 24 (A-I, K-Y, sin J y Z)
- **Imágenes**: ~27,000
- **Formato**: CSV (28x28 grayscale)
- **Tamaño**: ~50 MB

**Comando:**
```bash
kaggle datasets download -d datamunge/sign-language-mnist
```

### 3. ASL Dataset (Alternativa)
- **URL**: https://www.kaggle.com/datasets/ayuraj/asl-dataset
- **Clases**: 29
- **Imágenes**: ~3,000
- **Tamaño**: Pequeño

---

## 🛠️ Proceso Completo

```bash
# 1. Instalar dependencias
pip install kaggle

# 2. Configurar Kaggle (solo una vez)
# Descargar kaggle.json desde https://www.kaggle.com/settings
mkdir -p ~/.kaggle
mv ~/Downloads/kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json

# 3. Descargar dataset
cd /home/jotape/WorkSpace/ESP32-lenguajeDeSe-as
kaggle datasets download -d grassknoted/asl-alphabet

# 4. Organizar
python3 modelo/descargar_dataset.py --opcion 2 --zip asl-alphabet.zip

# 5. Entrenar
python3 modelo/entrenar_modelo.py --modelo transfer --epochs 40

# 6. Evaluar
python3 modelo/evaluar_modelo.py

# 7. Usar
python3 app2.py
```

---

## ⚡ Atajo Rápido

Si ya tienes Kaggle configurado:

```bash
cd /home/jotape/WorkSpace/ESP32-lenguajeDeSe-as

# Descargar y descomprimir
kaggle datasets download -d grassknoted/asl-alphabet
unzip asl-alphabet.zip -d modelo/temp_asl

# Organizar (el script detectará automáticamente la estructura)
python3 modelo/descargar_dataset.py --opcion 2 --zip asl-alphabet.zip

# Ver estadísticas
python3 -c "from modelo.descargar_dataset import DescargadorDataset; d = DescargadorDataset(); d.mostrar_estadisticas()"

# Entrenar
python3 modelo/entrenar_modelo.py --modelo transfer --epochs 40
```

---

## 🎯 Ventajas del Dataset Público

✅ **87,000 imágenes** ya listas
✅ **Variedad** de personas, fondos, iluminación
✅ **Balanceado** (~3,000 por letra)
✅ **Alta calidad** (200x200 RGB)
✅ **Listo para usar** en minutos

vs capturar manualmente:
- ❌ Requiere horas de captura
- ❌ Menos variedad
- ❌ Posible sesgo (una sola persona)

---

## 📝 Notas

- El dataset ASL Alphabet incluye clases extra (SPACE, DELETE, NOTHING) que puedes ignorar si solo quieres A-Z
- Puedes modificar `config.py` para ajustar las clases
- El dataset ya viene limpio y organizado
- Tiempo de descarga: ~5-10 minutos (depende de tu conexión)
- Espacio en disco: ~1.5 GB

---

## 🔧 Solución de Problemas

### Error: "kaggle: command not found"
```bash
pip install --user kaggle
# O
pip3 install kaggle
```

### Error: "401 Unauthorized"
- Verifica que `kaggle.json` esté en `~/.kaggle/`
- Verifica permisos: `chmod 600 ~/.kaggle/kaggle.json`
- Regenera el token en Kaggle settings

### Dataset no se organiza correctamente
- Verifica la estructura del ZIP descargado
- Ejecuta el script con `--opcion 1` para ver instrucciones
- Organiza manualmente si es necesario
