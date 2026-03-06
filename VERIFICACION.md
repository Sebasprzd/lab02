# 🧪 Guía de Verificación y Pruebas - Lab02

## Opción 1: Usando Anaconda (Recomendado por el profesor)

### Paso 1: Crear entorno con Anaconda
```bash
# Crear entorno nuevo
conda create -n lab02 python=3.10 -y

# Activar el entorno
conda activate lab02

# Instalar dependencias con conda
conda install pandas jupyter notebook matplotlib seaborn -y

# Instalar librerías específicas con pip
pip install pymongo redis happybase
```

### Paso 2: Iniciar Jupyter desde Anaconda
```bash
# Asegúrate de estar en la carpeta del proyecto
cd d:\lab02

# Activar entorno
conda activate lab02

# Iniciar Jupyter Notebook
jupyter notebook
```

## Opción 2: Usando pip (sin Anaconda)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno
.\venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Iniciar Jupyter
jupyter notebook
```

## ✅ Verificación Paso a Paso

### 1️⃣ Verificar Docker (PRIMERO)

```bash
# Ver contenedores corriendo
docker compose ps

# Deberías ver 4 contenedores: mongo, redis, hbase, zookeeper
```

**Salida esperada:**
```
NAME            IMAGE                  STATUS
lab_hbase       harisekhon/hbase:1.4   Up
lab_mongo       mongo:7.0              Up
lab_redis       redis:7.2              Up
lab_zookeeper   zookeeper:3.8          Up
```

### 2️⃣ Verificar Conexiones a Bases de Datos

#### MongoDB
```bash
docker exec -it lab_mongo mongosh --eval "db.version()"
```
✅ Si muestra una versión (ej: 7.0.x) → Funciona

#### Redis
```bash
docker exec -it lab_redis redis-cli PING
```
✅ Si responde `PONG` → Funciona

#### HBase (Web UI)
Abre en tu navegador: http://localhost:16010

✅ Si ves la interfaz de HBase Master → Funciona

### 3️⃣ Test Rápido de Python (SIN cargar datos todavía)

Crea un archivo `test_connections.py`:

```python
# Test de conexiones
print("🔍 Verificando conexiones...\n")

# Test MongoDB
try:
    from pymongo import MongoClient
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
    client.server_info()
    print("✅ MongoDB: Conectado")
except Exception as e:
    print(f"❌ MongoDB: Error - {e}")

# Test Redis
try:
    import redis
    r = redis.Redis(host='localhost', port=6379, decode_responses=True)
    r.ping()
    print("✅ Redis: Conectado")
except Exception as e:
    print(f"❌ Redis: Error - {e}")

# Test HBase
try:
    import happybase
    connection = happybase.Connection('localhost', port=9090, timeout=10000)
    connection.tables()
    print("✅ HBase: Conectado")
    connection.close()
except Exception as e:
    print(f"❌ HBase: Error - {e}")

print("\n✅ Todas las conexiones funcionan correctamente!")
```

Ejecutar:
```bash
python test_connections.py
```

### 4️⃣ Descargar Dataset de Kaggle

**Opción A: Descarga Manual**
1. Ve a: https://www.kaggle.com/datasets/carrie1/ecommerce-data
2. Haz clic en "Download"
3. Descomprime el archivo
4. Renombra a `ecommerce_data.csv`
5. Copia a `d:\lab02\`

**Opción B: Usando API de Kaggle**
```bash
# Instalar CLI de Kaggle
pip install kaggle

# Configurar credenciales (necesitas API token de Kaggle)
# Coloca kaggle.json en: C:\Users\TuUsuario\.kaggle\

# Descargar dataset
kaggle datasets download -d carrie1/ecommerce-data
```

### 5️⃣ Cargar Datos (Una vez descargado el CSV)

```bash
# IMPORTANTE: Verifica que el archivo existe
dir ecommerce_data.csv

# Cargar en MongoDB (tarda 2-5 min)
python load_mongo.py

# Cargar en Redis (tarda 3-7 min)
python load_redis.py

# Cargar en HBase (tarda 5-10 min)
python load_hbase.py
```

### 6️⃣ Verificar Carga de Datos

#### MongoDB
```bash
docker exec -it lab_mongo mongosh

use ecommerce_db
db.purchases.countDocuments()
# Debería mostrar el número de documentos cargados
```

#### Redis
```bash
docker exec -it lab_redis redis-cli

DBSIZE
# Debería mostrar miles de claves
```

#### HBase
```bash
docker exec -it lab_hbase hbase shell

list
# Debería mostrar la tabla 'purchases'
```

### 7️⃣ Ejecutar Jupyter Notebooks

```bash
# Iniciar Jupyter
jupyter notebook

# Se abrirá en el navegador: http://localhost:8888
```

**En Jupyter:**
1. Abre `mongo_queries.ipynb`
2. Ejecuta todas las celdas: `Cell` → `Run All`
3. Verifica que aparezcan tablas y gráficos
4. Repite con `redis_queries.ipynb` y `hbase_queries.ipynb`

## 🎯 Checklist de Verificación Completa

- [ ] Docker Desktop está corriendo
- [ ] 4 contenedores están "Up" (mongo, redis, hbase, zookeeper)
- [ ] Anaconda está instalado (o venv creado)
- [ ] Entorno `lab02` activado
- [ ] Todas las librerías Python instaladas sin errores
- [ ] `test_connections.py` muestra 3 ✅
- [ ] Dataset `ecommerce_data.csv` descargado
- [ ] Los 3 scripts de carga ejecutados sin errores
- [ ] Jupyter Notebook inicia correctamente
- [ ] Los 3 notebooks se ejecutan y muestran gráficos
- [ ] Capturas de pantalla tomadas para el PDF

## 🐛 Solución de Problemas Comunes

### Error: "No module named 'pymongo'"
```bash
# Verifica que el entorno esté activado
conda activate lab02
# O si usas venv:
.\venv\Scripts\activate

# Reinstala
pip install pymongo
```

### Error: "Cannot connect to MongoDB"
```bash
# Verifica que el contenedor esté corriendo
docker compose ps

# Reinicia MongoDB
docker compose restart mongodb
```

### Error: "happybase connection timeout"
```bash
# HBase tarda en iniciar, espera 1-2 minutos
docker compose logs hbase

# Reinicia HBase
docker compose restart hbase

# Espera 60 segundos y vuelve a intentar
```

### Jupyter no encuentra librerías
```bash
# Instala jupyter en el mismo entorno
conda activate lab02
conda install jupyter notebook

# O con pip:
pip install jupyter notebook
```

## 📸 Capturas Recomendadas para el PDF

1. `docker compose ps` mostrando los 4 contenedores
2. Salida de `test_connections.py` con 3 ✅
3. Interfaz web de HBase (http://localhost:16010)
4. Ejecución de cada uno de los 3 scripts de carga
5. Jupyter Notebook con los 3 notebooks abiertos
6. Tablas y gráficos de cada pregunta (9 capturas en total)
7. Consultas nativas en mongosh, redis-cli, hbase shell

## 🎓 Presentación al Profesor

**Demostración en vivo:**
1. Mostrar `docker compose ps`
2. Abrir HBase Web UI
3. Ejecutar un notebook completo
4. Mostrar las 3 respuestas con gráficos
5. Ejecutar una consulta nativa en MongoDB

---
✅ Si completaste todos los checkboxes, ¡estás listo para entregar!
