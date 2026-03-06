# Laboratorio 2 - Bases de Datos NoSQL con Docker

Este proyecto implementa un análisis de datos de eCommerce utilizando tres bases de datos NoSQL: **MongoDB**, **Redis** y **Apache HBase**, todas ejecutándose en contenedores Docker.

## 📁 Estructura del Proyecto

```
lab02/
├── docker-compose.yml          # Configuración de contenedores
├── requirements.txt            # Dependencias Python
├── load_mongo.py              # Script para cargar datos en MongoDB
├── load_redis.py              # Script para cargar datos en Redis
├── load_hbase.py              # Script para cargar datos en HBase
├── mongo_queries.ipynb        # Consultas y análisis en MongoDB
├── redis_queries.ipynb        # Consultas y análisis en Redis
├── hbase_queries.ipynb        # Consultas y análisis en HBase
└── README.md                  # Este archivo
```

## 🔧 Requisitos Previos

1. **Docker Desktop** instalado y corriendo en Windows
2. **Python 3.8+** instalado
3. Dataset de Kaggle descargado

## 📥 Paso 1: Descargar el Dataset

1. Ve a Kaggle: https://www.kaggle.com/datasets/carrie1/ecommerce-data
2. Descarga el dataset (archivo CSV)
3. Renombra el archivo a `ecommerce_data.csv`
4. Coloca el archivo en la carpeta `d:\lab02`

**Alternativas de datasets si el anterior no está disponible:**
- https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store
- https://www.kaggle.com/datasets/vijayuv/onlineretail

## 🐳 Paso 2: Levantar las Bases de Datos con Docker

Las tres bases de datos están configuradas en `docker-compose.yml`:

```bash
# Levantar todos los contenedores
docker compose up -d

# Verificar que estén corriendo
docker compose ps

# Ver logs si hay problemas
docker compose logs
```

**Puertos utilizados:**
- MongoDB: `27017`
- Redis: `6379`
- HBase Master: `16000`, `16010` (Web UI)
- HBase Thrift: `9090` (para Python)
- Zookeeper: `2181` (requerido por HBase)

**Verificar servicios:**
```bash
# MongoDB
docker exec -it lab_mongo mongosh

# Redis
docker exec -it lab_redis redis-cli

# HBase Web UI
# Abrir en navegador: http://localhost:16010
```

## 📦 Paso 3: Instalar Dependencias de Python

### Opción A: Con Anaconda (Recomendado)

```bash
# Crear entorno conda
conda create -n lab02 python=3.10 -y

# Activar entorno
conda activate lab02

# Instalar dependencias principales con conda
conda install pandas jupyter notebook matplotlib seaborn -y

# Instalar librerías de bases de datos con pip
pip install pymongo redis happybase
```

### Opción B: Con pip (sin Anaconda)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno
.\venv\Scripts\activate

# Instalar todas las dependencias
pip install -r requirements.txt
```

### Verificar instalación

```bash
# Ejecutar script de verificación
python test_connections.py
```

Deberías ver ✅ para MongoDB, Redis y HBase.

## 📊 Paso 4: Cargar Datos en las Bases de Datos

**Importante:** Asegúrate de que el archivo `ecommerce_data.csv` esté en la carpeta del proyecto.

### MongoDB
```bash
python load_mongo.py
```

### Redis
```bash
python load_redis.py
```

### HBase
```bash
python load_hbase.py
```

**Notas:**
- Cada script limpia los datos existentes antes de cargar
- El proceso puede tardar varios minutos dependiendo del tamaño del dataset
- Si usas un nombre diferente para el CSV, pásalo como argumento:
  ```bash
  python load_mongo.py mi_archivo.csv
  ```

## 🔍 Paso 5: Ejecutar Consultas en Jupyter Notebooks

### Iniciar Jupyter
```bash
jupyter notebook
```

### Abrir y ejecutar los notebooks:
1. **mongo_queries.ipynb** - Análisis con MongoDB
2. **redis_queries.ipynb** - Análisis con Redis
3. **hbase_queries.ipynb** - Análisis con HBase

Cada notebook responde las **3 preguntas**:
1. ✅ ¿Cuál es la categoría más vendida?
2. ✅ ¿Qué marca tiene más ingresos?
3. ✅ ¿Qué mes tiene más ventas?

Cada respuesta incluye:
- **Tabla** con los resultados
- **Gráfico** (barras o líneas según corresponda)

## 📝 Paso 6: Consultas Nativas

### MongoDB (mongosh)
```bash
docker exec -it lab_mongo mongosh

use ecommerce_db

# Ver colecciones
show collections

# Categoría más vendida
db.purchases.aggregate([
  { $match: { Quantity: { $exists: true }, Category: { $exists: true } } },
  { $group: { _id: "$Category", total: { $sum: "$Quantity" } } },
  { $sort: { total: -1 } },
  { $limit: 10 }
])

# Marca con más ingresos
db.purchases.aggregate([
  { $match: { Quantity: { $exists: true }, UnitPrice: { $exists: true }, Brand: { $exists: true } } },
  { $project: { Brand: 1, revenue: { $multiply: ["$Quantity", "$UnitPrice"] } } },
  { $group: { _id: "$Brand", total_revenue: { $sum: "$revenue" } } },
  { $sort: { total_revenue: -1 } },
  { $limit: 10 }
])

# Mes con más ventas
db.purchases.aggregate([
  { $match: { InvoiceDate: { $exists: true }, Quantity: { $exists: true } } },
  { $group: { _id: { year: { $year: "$InvoiceDate" }, month: { $month: "$InvoiceDate" } }, total: { $sum: "$Quantity" } } },
  { $sort: { total: -1 } },
  { $limit: 10 }
])
```

### Redis (redis-cli)
```bash
docker exec -it lab_redis redis-cli

# Ver todas las claves
KEYS *

# Top categorías vendidas
ZREVRANGE category_sales 0 9 WITHSCORES

# Top marcas por ingresos
ZREVRANGE brand_revenue 0 9 WITHSCORES

# Ver una compra específica
HGETALL purchase:0

# Contar total de compras
DBSIZE
```

### HBase (hbase shell)
```bash
docker exec -it lab_hbase hbase shell

# Ver tablas
list

# Describir tabla
describe 'purchases'

# Ver primeros registros
scan 'purchases', {LIMIT => 5}

# Contar registros (puede tardar)
count 'purchases', INTERVAL => 10000

# Ver registro específico
get 'purchases', 'row_00000000'
```

## 🛠️ Solución de Problemas

### Docker no inicia los contenedores
```bash
# Detener todo
docker compose down

# Limpiar volúmenes si es necesario
docker compose down -v

# Volver a levantar
docker compose up -d
```

### Error de conexión en Python
```bash
# Verificar que los contenedores estén corriendo
docker compose ps

# Reiniciar un contenedor específico
docker compose restart mongodb
docker compose restart redis
docker compose restart hbase
```

### HBase Thrift no responde
```bash
# Ver logs de HBase
docker compose logs hbase

# Reiniciar HBase
docker compose restart hbase

# Esperar 30-60 segundos para que inicie completamente
```

### Dataset con columnas diferentes
Si tu dataset tiene nombres de columnas diferentes, edita los scripts de carga:
- Cambia los nombres de columnas en `load_mongo.py`, `load_redis.py`, `load_hbase.py`
- Actualiza las consultas en los notebooks

## 📤 Entrega del Laboratorio

### Archivos requeridos para el ZIP:

1. ✅ `docker-compose.yml`
2. ✅ `load_mongo.py`
3. ✅ `load_redis.py`
4. ✅ `load_hbase.py`
5. ✅ `mongo_queries.ipynb`
6. ✅ `redis_queries.ipynb`
7. ✅ `hbase_queries.ipynb`
8. 📄 Documento PDF con:
   - Pasos realizados
   - Explicación de cada BD
   - Capturas de pantalla
   - Resultados de consultas
   - Conclusiones

### Crear el ZIP
```bash
# En PowerShell
Compress-Archive -Path *.yml,*.py,*.ipynb,requirements.txt,README.md -DestinationPath lab02.zip
```

## 📚 Explicación de las Bases de Datos

### MongoDB (Base de Datos de Documentos)
- **Tipo:** NoSQL orientada a documentos (JSON/BSON)
- **Ventajas:** Flexible, fácil de escalar, consultas complejas con agregaciones
- **Uso en el lab:** Almacenamos cada compra como documento JSON con todos sus campos
- **Caso de uso real:** Aplicaciones web, APIs REST, catálogos de productos

### Redis (Almacenamiento Clave-Valor en Memoria)
- **Tipo:** NoSQL en memoria, clave-valor, con estructuras de datos avanzadas
- **Ventajas:** Ultra rápido, soporta Hashes, Sets, Sorted Sets
- **Uso en el lab:** Pre-agregamos datos en Sorted Sets para consultas instantáneas
- **Caso de uso real:** Caché, sesiones, rankings en tiempo real, contadores

### Apache HBase (Base de Datos Columnar)
- **Tipo:** NoSQL orientada a columnas, basada en Bigtable de Google
- **Ventajas:** Escalable a petabytes, lectura/escritura rápida de grandes volúmenes
- **Uso en el lab:** Almacenamos datos en familias de columnas (info, pricing, customer)
- **Caso de uso real:** Big Data, IoT, logs, datos de sensores, análisis históricos

## 🎯 Conclusiones Esperadas

1. **Rendimiento:** Redis es el más rápido para consultas pre-agregadas, MongoDB es versátil, HBase es mejor para escaneos masivos
2. **Modelado:** Cada BD requiere un modelo diferente (documentos vs. clave-valor vs. columnas)
3. **Casos de uso:** No existe "la mejor" BD, depende del problema a resolver
4. **Escalabilidad:** Las tres escalan horizontalmente pero de formas diferentes

## 📧 Soporte

Si tienes problemas:
1. Revisa que Docker esté corriendo
2. Verifica que todos los puertos estén libres
3. Revisa los logs: `docker compose logs [servicio]`
4. Asegúrate de que el dataset esté en el formato correcto

## 📄 Licencia

Este proyecto es para fines educativos.

---
**Fecha:** Marzo 2026  
**Curso:** Bases de Datos NoSQL  
**Plataforma:** Docker en Windows
