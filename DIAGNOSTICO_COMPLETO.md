# 🔍 DIAGNÓSTICO COMPLETO DEL LAB02

**Fecha:** 6 de marzo de 2026  
**Sistema:** Windows con Docker Desktop, Conda, JupyterLab, VS Code

---

## ✅ ESTADO ACTUAL

### 1. Docker Containers: ✅ FUNCIONANDO
```
✓ lab_mongo   (MongoDB 7.0)   - Puerto 27017
✓ lab_redis   (Redis 7.2)     - Puerto 6379  
✓ lab_hbase   (HBase 1.4)     - Puertos 9090, 16010
✓ Zookeeper en uso
```

**Todos los contenedores están UP y corriendo correctamente.**

---

### 2. Dataset: ⚠️ PROBLEMA DETECTADO

**Archivo encontrado:** `data/kz.csv` (298 MB)

**Columnas actuales del dataset:**
```
event_time, order_id, product_id, category_id, category_code, brand, price, user_id
```

**Columnas esperadas por los scripts:**
```
InvoiceNo, StockCode, Description, Category, Brand, InvoiceDate, Quantity, UnitPrice, CustomerID, Country
```

❌ **PROBLEMA:** Los scripts actual de carga (`load_mongo.py`, `load_redis.py`, `load_hbase.py`) y notebooks están diseñados para un dataset diferente.

---

### 3. Python/Conda: ⚠️ NO CONFIGURADO EN TERMINAL

**Estado actual:**
- ❌ `python` no reconocido en PowerShell
- ❌ `conda` no reconocido en PowerShell  
- ❌ `pip` no reconocido en PowerShell

**Causa:** El entorno conda no está activado en el terminal de VS Code.

---

## 🛠️ SOLUCIONES

### Opción A: Adaptar Scripts al Dataset Actual (kz.csv)

**Mapeo de columnas:**
```
event_time     → InvoiceDate
order_id       → InvoiceNo
category_code  → Category
brand          → Brand
price          → UnitPrice
user_id        → CustomerID
```

**Columnas calculadas/generadas:**
```
Quantity = 1 (asumir 1 unidad por evento)
StockCode = product_id
Country = "Unknown" (o extraer si existe)
```

### Opción B: Descargar Dataset Correcto de Kaggle

**Dataset recomendado:**
- https://www.kaggle.com/datasets/carrie1/ecommerce-data
- Nombre: "Online Retail Data Set"
- Renombrar a: `ecommerce_data.csv`
- Ubicación: `C:\Users\Estudiante\Documents\lab02\`

---

## 📝 PASOS PARA RESOLVER

### Paso 1: Activar Conda en VS Code

**Opción A - Usar Anaconda PowerShell Prompt:**
1. Cierra el terminal actual en VS Code
2. Abre "Anaconda PowerShell Prompt" desde el menú de Windows
3. Navega al directorio:
   ```bash
   cd C:\Users\Estudiante\Documents\lab02
   ```
4. Activa el entorno:
   ```bash
   conda activate lab02
   ```

**Opción B - Configurar VS Code para usar Conda:**
1. En VS Code: `Ctrl + Shift + P`
2. Busca: "Python: Select Interpreter"
3. Selecciona el intérprete de conda (lab02)
4. Abre nuevo terminal (debe activarse automáticamente)

**Opción C - Activar manualmente en PowerShell:**
```powershell
# Inicializar conda para PowerShell (solo una vez)
& "C:\Users\Estudiante\anaconda3\Scripts\conda.exe" init powershell

# Reiniciar terminal, luego:
conda activate lab02
```

### Paso 2: Verificar Instalación de Paquetes

```bash
# Dentro del entorno activado
conda activate lab02

# Verificar paquetes instalados
pip list | findstr "pymongo redis happybase pandas"

# Si falta alguno, instalar:
pip install pymongo redis happybase pandas matplotlib seaborn jupyter jupyterlab
```

### Paso 3: Probar Conexiones

```bash
python test_connections.py
```

**Salida esperada:**
```
✅ MongoDB conectado - Versión: 7.0.x
✅ Redis conectado - Versión: 7.2.x  
✅ HBase conectado - Tablas disponibles: 0
```

### Paso 4A: Adaptar Scripts al Dataset Actual

He creado scripts adaptados (ver archivos nuevos):
- `load_mongo_kz.py`
- `load_redis_kz.py`
- `load_hbase_kz.py`

Ejecutar:
```bash
python load_mongo_kz.py
python load_redis_kz.py
python load_hbase_kz.py
```

### Paso 4B: O Usar Dataset Original

1. Descargar de Kaggle: https://www.kaggle.com/datasets/carrie1/ecommerce-data
2. Renombrar a `ecommerce_data.csv`
3. Colocar en la raíz del proyecto
4. Ejecutar scripts originales:
   ```bash
   python load_mongo.py
   python load_redis.py
   python load_hbase.py
   ```

---

## 🧪 VERIFICACIÓN FINAL

### 1. Verificar Carga MongoDB
```bash
docker exec -it lab_mongo mongosh

use ecommerce_db
db.purchases.countDocuments()
db.purchases.findOne()
exit
```

### 2. Verificar Carga Redis  
```bash
docker exec -it lab_redis redis-cli

DBSIZE
ZREVRANGE category_sales 0 4 WITHSCORES
exit
```

### 3. Verificar Carga HBase
Abrir navegador: http://localhost:16010  
Debe mostrar la tabla `purchases`

### 4. Ejecutar Notebooks

```bash
# Con entorno activado
jupyter lab

# O
jupyter notebook
```

Abrir y ejecutar:
- `mongo_queries.ipynb` → Cell > Run All
- `redis_queries.ipynb` → Cell > Run All  
- `hbase_queries.ipynb` → Cell > Run All

---

## 📊 CHECKLIST DE VERIFICACIÓN

- [ ] Docker containers corriendo (4 servicios)
- [ ] Conda activado en terminal
- [ ] Paquetes Python instalados (pymongo, redis, happybase, pandas)
- [ ] `test_connections.py` ejecuta sin errores
- [ ] Dataset correcto disponible
- [ ] Scripts de carga ejecutados exitosamente
- [ ] MongoDB tiene datos (`countDocuments() > 0`)
- [ ] Redis tiene datos (`DBSIZE > 0`)
- [ ] HBase tiene tabla `purchases`
- [ ] Notebooks se ejecutan sin errores
- [ ] Gráficos se visualizan correctamente

---

## 🐛 ERRORES COMUNES Y SOLUCIONES

### Error: "python no se reconoce como comando"
**Solución:** Activar entorno conda primero
```bash
conda activate lab02
```

### Error: "No module named 'pymongo'"
**Solución:** Instalar paquetes
```bash
pip install -r requirements.txt
```

### Error: "FileNotFoundError: ecommerce_data.csv"
**Solución:** 
- Opción 1: Usar `data/kz.csv` con scripts adaptados
- Opción 2: Descargar dataset correcto de Kaggle

### Error: "Connection refused - MongoDB/Redis/HBase"
**Solución:** Verificar containers
```bash
docker compose ps
docker compose restart mongodb
docker compose restart redis
docker compose restart hbase
```

### Error: "HBase Thrift timeout"
**Solución:** Esperar 1-2 minutos después de iniciar HBase
```bash
docker compose restart hbase
# Esperar 60 segundos
python test_connections.py
```

---

## 📦 ENTREGABLES FINALES

Para completar el laboratorio necesitas:

1. ✅ **Docker Compose funcionando**
   - `docker-compose.yml`
   - Captura: `docker compose ps`

2. ✅ **Scripts de carga**
   - `load_mongo.py` (o `load_mongo_kz.py`)
   - `load_redis.py` (o `load_redis_kz.py`)
   - `load_hbase.py` (o `load_hbase_kz.py`)

3. ✅ **Notebooks con consultas**
   - `mongo_queries.ipynb` - Con 3 preguntas respondidas
   - `redis_queries.ipynb` - Con 3 preguntas respondidas
   - `hbase_queries.ipynb` - Con 3 preguntas respondidas

4. ✅ **PDF con documentación**
   - Introducción
   - Explicación de cada base de datos (MongoDB, Redis, HBase)
   - Capturas de docker, carga de datos, consultas nativas
   - Capturas de notebooks con tablas y gráficos
   - Conclusiones

---

## 📸 CAPTURAS NECESARIAS PARA EL PDF

1. **Docker:**
   - `docker compose ps` mostrando 4 containers
   - Web UI de HBase (http://localhost:16010)

2. **Carga de datos:**
   - Salida de `python load_mongo.py`
   - Salida de `python load_redis.py`
   - Salida de `python load_hbase.py`

3. **Consultas nativas:**
   - MongoDB shell con agregación
   - Redis CLI con comandos
   - HBase shell (opcional)

4. **Notebooks:**
   - Jupyter con los 3 notebooks abiertos
   - Cada tabla de resultados (9 tablas total)
   - Cada gráfico (9 gráficos total)

5. **Resultados:**
   - Respuesta a pregunta 1 (Categoría más vendida)
   - Respuesta a pregunta 2 (Marca con más ingresos)
   - Respuesta a pregunta 3 (Mes con más ventas)

---

## 🎯 PRÓXIMOS PASOS INMEDIATOS

1. Activar conda en el terminal
2. Ejecutar `test_connections.py`
3. Decidir: ¿Adaptar scripts a kz.csv o descargar dataset correcto?
4. Cargar datos en las 3 bases de datos
5. Ejecutar notebooks
6. Tomar capturas
7. Crear PDF con documentación

¡Buena suerte! 🚀
