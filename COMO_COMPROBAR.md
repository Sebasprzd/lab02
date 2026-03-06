# 🚀 GUÍA RÁPIDA - Cómo Comprobar el Funcionamiento

## ✅ Estado Actual

**Docker:** ✅ Funcionando correctamente
- MongoDB, Redis, HBase y Zookeeper están corriendo

## 📋 Pasos para Verificar Todo

### 1. Instalar Python o Anaconda (si no lo tienes)

#### Opción A: Anaconda (RECOMENDADO por el profesor)
1. Descarga Anaconda: https://www.anaconda.com/download
2. Instala Anaconda (siguiente, siguiente, siguiente...)
3. Abre **Anaconda Prompt** desde el menú inicio

#### Opción B: Python directo
1. Descarga Python: https://www.python.org/downloads/
2. Durante instalación: ✅ marca "Add Python to PATH"
3. Abre **PowerShell**

### 2. Verificar Docker (YA ESTÁ LISTO ✅)

Abre PowerShell y ejecuta:
```powershell
cd D:\lab02
docker compose ps
```

Deberías ver 4 contenedores corriendo.

### 3. Configurar Entorno Python

**Si usas Anaconda Prompt:**
```bash
# Ir a la carpeta del proyecto
cd D:\lab02

# Crear entorno
conda create -n lab02 python=3.10 -y

# Activar entorno
conda activate lab02

# Instalar dependencias
conda install pandas jupyter notebook matplotlib seaborn -y
pip install pymongo redis happybase
```

**Si usas Python normal (PowerShell):**
```powershell
cd D:\lab02

# Crear entorno virtual
python -m venv venv

# Activar entorno
.\venv\Scripts\activate

# Instalar dependencias
pip install pandas pymongo redis happybase jupyter notebook matplotlib seaborn
```

### 4. Probar Conexiones

```bash
# Ejecutar script de verificación
python test_connections.py
```

**Salida esperada:**
```
🔍 VERIFICACIÓN DE CONEXIONES - LAB02
1️⃣  Probando MongoDB (localhost:27017)...
   ✅ MongoDB conectado - Versión: 7.0.x
2️⃣  Probando Redis (localhost:6379)...
   ✅ Redis conectado - Versión: 7.2.x
3️⃣  Probando HBase Thrift (localhost:9090)...
   ✅ HBase conectado - Tablas disponibles: 0
✅ VERIFICACIÓN COMPLETADA
```

### 5. Descargar Dataset de Kaggle

1. Ve a: https://www.kaggle.com/datasets/carrie1/ecommerce-data
2. Si no tienes cuenta, créala (gratis)
3. Descarga el CSV
4. Renómbralo a `ecommerce_data.csv`
5. Ponlo en `D:\lab02\`

### 6. Cargar Datos

```bash
# MongoDB (tarda 2-5 minutos)
python load_mongo.py

# Redis (tarda 3-7 minutos)  
python load_redis.py

# HBase (tarda 5-10 minutos)
python load_hbase.py
```

### 7. Iniciar Jupyter Notebook

```bash
# Asegúrate de que el entorno esté activado
# conda activate lab02  (si usas Anaconda)
# .\venv\Scripts\activate  (si usas venv)

# Iniciar Jupyter
jupyter notebook
```

Se abrirá automáticamente en tu navegador: http://localhost:8888

### 8. Ejecutar Notebooks

En Jupyter:
1. Abre `mongo_queries.ipynb`
2. Menu: `Cell` → `Run All`
3. Espera a que se ejecuten todas las celdas
4. Deberías ver tablas y gráficos

Repite con:
- `redis_queries.ipynb`
- `hbase_queries.ipynb`

## 🎯 Comprobación Visual

### Verificar que funciona:

**✅ MongoDB:**
```bash
docker exec -it lab_mongo mongosh --eval "show dbs"
```

**✅ Redis:**
```bash
docker exec -it lab_redis redis-cli PING
```
Debe responder: `PONG`

**✅ HBase:**
Abre en navegador: http://localhost:16010
Deberías ver la interfaz web de HBase.

**✅ Jupyter:**
Debe mostrar gráficos como:
- Gráfico de barras de categorías
- Gráfico de barras de marcas
- Gráfico de líneas de ventas por mes

## 🐛 Problemas Comunes

### "Python no se reconoce como comando"
→ Reinstala Python marcando "Add to PATH"
→ O usa Anaconda Prompt en lugar de PowerShell

### "No module named 'pymongo'"
→ Activa el entorno: `conda activate lab02`
→ Instala: `pip install pymongo`

### "HBase connection timeout"
→ Espera 1-2 minutos después de iniciar Docker
→ Reinicia: `docker compose restart hbase`

### "No such file 'ecommerce_data.csv'"
→ Verifica que el archivo esté en D:\lab02
→ Verifica el nombre exacto del archivo

## 📸 Capturas para el PDF

Toma capturas de:
1. `docker compose ps` (contenedores corriendo)
2. Ejecución de `test_connections.py`
3. HBase Web UI (http://localhost:16010)
4. Jupyter con los 3 notebooks
5. Cada gráfico de los notebooks (9 gráficos en total)
6. Una consulta nativa en MongoDB

## ✅ Checklist Final

- [ ] Docker con 4 contenedores corriendo
- [ ] Anaconda o Python instalado
- [ ] Entorno lab02 creado y activado
- [ ] test_connections.py muestra 3 ✅
- [ ] Dataset descargado en D:\lab02
- [ ] Los 3 scripts de carga ejecutados
- [ ] Jupyter abre en navegador
- [ ] Los 3 notebooks muestran gráficos
- [ ] Capturas tomadas
- [ ] PDF con explicaciones listo

## 🎓 Para Mostrar al Profesor

1. Ejecuta: `docker compose ps`
2. Ejecuta: `python test_connections.py`
3. Abre Jupyter y ejecuta un notebook completo
4. Muestra los 3 gráficos de cada pregunta
5. Ejecuta una consulta nativa en MongoDB

¡Listo para entregar! 🎉
