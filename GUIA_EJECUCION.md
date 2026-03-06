# ✅ GUÍA DE EJECUCIÓN PASO A PASO - Lab02

**Sistema:** Windows con Docker Desktop, Conda, VS Code  
**Estado:** Todo configurado, listo para ejecutar

---

## 🎯 OBJETIVO

Verificar que el laboratorio funciona correctamente y está listo para entregar.

---

## 📋 PASOS DE EJECUCIÓN

### ✅ PASO 1: Verificar Docker (YA COMPLETADO)

Los contenedores están funcionando correctamente:
- ✅ MongoDB en puerto 27017
- ✅ Redis en puerto 6379
- ✅ HBase en puertos 9090, 16010

```powershell
# Verificar estado
docker compose ps
```

---

### ⚠️ PASO 2: Activar Entorno Conda (REQUERIDO)

**El problema actual:** Python/conda no está activo en el terminal de VS Code.

**SOLUCIONES:**

#### Opción A - Abrir Anaconda PowerShell Prompt

1. **Cerrar el terminal actual en VS Code**
2. **Abrir "Anaconda PowerShell Prompt" desde el menú de Windows**
3. **Navegar al proyecto:**
   ```bash
   cd C:\Users\Estudiante\Documents\lab02
   ```
4. **Activar entorno (si no existe, crearlo):**
   ```bash
   # Si el entorno ya existe:
   conda activate lab02
   
   # Si NO existe, crearlo:
   conda create -n lab02 python=3.10 -y
   conda activate lab02
   ```

#### Opción B - Configurar Terminal de VS Code

1. En VS Code presiona: `Ctrl + Shift + P`
2. Escribe: `Terminal: Select Default Profile`
3. Selecciona: `Command Prompt` o `PowerShell`
4. Cierra y abre nuevo terminal
5. Ejecuta:
   ```powershell
   # Inicializar conda en PowerShell (SOLO UNA VEZ)
   C:\Users\Estudiante\anaconda3\Scripts\conda.exe init powershell
   
   # Cerrar y abrir terminal nuevamente
   # Luego activar:
   conda activate lab02
   ```

#### Opción C - Usar Python de Anaconda directamente

```powershell
# Usar ruta completa (ajustar según tu instalación)
C:\Users\Estudiante\anaconda3\envs\lab02\python.exe --version
```

**CONFIRMACIÓN:** Debes ver `(lab02)` al inicio de la línea del terminal.

---

### ✅ PASO 3: Instalar Dependencias Python

```bash
# Con entorno activado (lab02)
pip install pymongo redis happybase pandas matplotlib seaborn jupyter jupyterlab

# O usar requirements.txt
pip install -r requirements.txt
```

**Verificar instalación:**
```bash
pip list | findstr "pymongo redis happybase pandas"
```

**Salida esperada:**
```
happybase       x.x.x
pandas          x.x.x
pymongo         x.x.x
redis           x.x.x
```

---

### ✅ PASO 4: Probar Conexiones a Bases de Datos

```bash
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

**Si falla HBase:**
- Espera 1-2 minutos después de iniciar Docker
- Reinicia: `docker compose restart hbase`
- Espera 60 segundos y vuelve a probar

---

### ✅ PASO 5: Cargar Datos en las Bases de Datos

**IMPORTANTE:** Usaremos el dataset `data/kz.csv` con scripts adaptados.

#### 5.1 Cargar MongoDB (2-5 minutos)

```bash
python load_mongo_kz.py
```

**Salida esperada:**
```
CARGANDO DATOS A MONGODB
Dataset: data/kz.csv

✓ Conexión exitosa a MongoDB
Leyendo archivo data/kz.csv...
✓ Archivo leído: XXXXXX registros
...
✓ XXXXXX registros insertados exitosamente en MongoDB
✓ PROCESO COMPLETADO EXITOSAMENTE!
```

**Verificar:**
```bash
docker exec -it lab_mongo mongosh --eval "use ecommerce_db; db.purchases.countDocuments()"
```

#### 5.2 Cargar Redis (3-7 minutos)

```bash
python load_redis_kz.py
```

**Salida esperada:**
```
CARGANDO DATOS A REDIS  
Dataset: data/kz.csv

✓ Conexión exitosa a Redis
...
✓ XXXXXX registros cargados exitosamente en Redis
TOP 5 CATEGORÍAS POR CANTIDAD VENDIDA
...
✓ PROCESO COMPLETADO EXITOSAMENTE!
```

**Verificar:**
```bash
docker exec -it lab_redis redis-cli DBSIZE
```

#### 5.3 Cargar HBase (5-15 minutos)

⚠️ **ESTE ES EL MÁS LENTO - Ten paciencia**

```bash
python load_hbase_kz.py
```

**Salida esperada:**
```
CARGANDO DATOS A HBASE
Dataset: data/kz.csv

✓ Conexión exitosa a HBase
...
Insertados 1000/XXXXXX registros...
Insertados 2000/XXXXXX registros...
...
✓ PROCESO COMPLETADO EXITOSAMENTE!
```

**Verificar:**
Abre navegador en: **http://localhost:16010**  
Debes ver la tabla `purchases` en la interfaz web.

---

### ✅ PASO 6: Ejecutar Notebooks en Jupyter

```bash
# Con entorno conda activado
jupyter lab

# O si prefieres Jupyter Notebook:
jupyter notebook
```

Se abrirá automáticamente en: **http://localhost:8888**

#### 6.1 Ejecutar mongo_queries.ipynb

1. Abrir `mongo_queries.ipynb`
2. Menu: `Run` → `Run All Cells`
3. Esperar a que se ejecuten todas las celdas
4. **Verificar que aparezcan:**
   - ✅ Tabla de categorías más vendidas
   - ✅ Gráfico de barras de categorías
   - ✅ Tabla de marcas con más ingresos
   - ✅ Gráfico de barras de marcas
   - ✅ Tabla de ventas por mes
   - ✅ Gráfico de líneas de ventas por mes

#### 6.2 Ejecutar redis_queries.ipynb

1. Abrir `redis_queries.ipynb`
2. Menu: `Run` → `Run All Cells`
3. **Verificar los mismos 6 elementos** (tablas + gráficos)

#### 6.3 Ejecutar hbase_queries.ipynb

1. Abrir `hbase_queries.ipynb`
2. Menu: `Run` → `Run All Cells`
3. **Verificar los mismos 6 elementos** (tablas + gráficos)

---

### ✅ PASO 7: Consultas Nativas (Para el PDF)

#### MongoDB - Consulta Nativa

```bash
docker exec -it lab_mongo mongosh
```

Dentro de mongosh:
```javascript
use ecommerce_db

// Categoría más vendida
db.purchases.aggregate([
  { $match: { Quantity: { $exists: true }, Category: { $exists: true } } },
  { $group: { _id: "$Category", total_quantity: { $sum: "$Quantity" } } },
  { $sort: { total_quantity: -1 } },
  { $limit: 10 }
])

// Salir
exit
```

**📸 TOMA CAPTURA** de esta consulta y su resultado.

#### Redis - Consulta Nativa

```bash
docker exec -it lab_redis redis-cli
```

Dentro de redis-cli:
```bash
# Top categorías vendidas
ZREVRANGE category_sales 0 9 WITHSCORES

# Top marcas por ingresos
ZREVRANGE brand_revenue 0 9 WITHSCORES

# Salir
exit
```

**📸 TOMA CAPTURA** de estos comandos y resultados.

#### HBase - Web UI

Abre en navegador: **http://localhost:16010**

**📸 TOMA CAPTURA** de:
- Página principal mostrando HBase Master
- Sección "Tables" mostrando tabla `purchases`

---

## 📸 CAPTURAS NECESARIAS PARA EL PDF

### 1. Docker (2 capturas)
- [ ] `docker compose ps` mostrando 4 contenedores UP
- [ ] HBase Web UI (http://localhost:16010)

### 2. Conexiones (1 captura)
- [ ] Salida de `python test_connections.py`

### 3. Carga de Datos (3 capturas)
- [ ] Salida final de `load_mongo_kz.py`
- [ ] Salida final de `load_redis_kz.py`
- [ ] Salida final de `load_hbase_kz.py`

### 4. Consultas Nativas (3 capturas)
- [ ] MongoDB shell con consulta de agregación
- [ ] Redis CLI con comandos ZREVRANGE
- [ ] HBase Web UI mostrando tabla

### 5. Notebooks Jupyter (9 capturas - 3 por notebook)
- [ ] mongo_queries.ipynb - Pregunta 1 (tabla + gráfico)
- [ ] mongo_queries.ipynb - Pregunta 2 (tabla + gráfico)
- [ ] mongo_queries.ipynb - Pregunta 3 (tabla + gráfico)
- [ ] redis_queries.ipynb - Pregunta 1 (tabla + gráfico)
- [ ] redis_queries.ipynb - Pregunta 2 (tabla + gráfico)
- [ ] redis_queries.ipynb - Pregunta 3 (tabla + gráfico)
- [ ] hbase_queries.ipynb - Pregunta 1 (tabla + gráfico)
- [ ] hbase_queries.ipynb - Pregunta 2 (tabla + gráfico)
- [ ] hbase_queries.ipynb - Pregunta 3 (tabla + gráfico)

**Total: 18 capturas**

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### Error: "comando no reconocido" (python, conda, pip)

**Causa:** Entorno conda no activado  
**Solución:** Ver PASO 2 arriba

### Error: "No module named 'pymongo'"

**Causa:** Paquetes no instalados  
**Solución:**
```bash
conda activate lab02
pip install -r requirements.txt
```

### Error: "FileNotFoundError: ecommerce_data.csv"

**Causa:** Usando scripts antiguos en lugar de los nuevos  
**Solución:** Usar scripts con sufijo `_kz`:
- ✅ `load_mongo_kz.py`
- ✅ `load_redis_kz.py`
- ✅ `load_hbase_kz.py`

### Error: "HBase connection timeout"

**Causa:** HBase aún está iniciando  
**Solución:**
```bash
docker compose restart hbase
# Esperar 60-90 segundos
python test_connections.py
```

### Error: "Jupyter no se reconoce"

**Causa:** No instalado o entorno no activado  
**Solución:**
```bash
conda activate lab02
pip install jupyterlab jupyter
jupyter lab
```

---

## ✅ CHECKLIST FINAL

- [ ] Docker: 4 contenedores corriendo
- [ ] Conda: Entorno lab02 activado
- [ ] Python: Paquetes instalados (pymongo, redis, happybase)
- [ ] Conexiones: test_connections.py muestra 3 ✅
- [ ] MongoDB: Datos cargados (verificado con countDocuments)
- [ ] Redis: Datos cargados (verificado con DBSIZE)
- [ ] HBase: Datos cargados (verificado en Web UI)
- [ ] Notebooks: 3 notebooks ejecutados sin errores
- [ ] Gráficos: 9 gráficos visualizados correctamente
- [ ] Capturas: 18 capturas tomadas
- [ ] PDF: Documento con explicaciones preparado

---

## 🎓 LISTO PARA ENTREGAR

Tu ZIP debe contener:

```
lab02.zip
│
├── docker-compose.yml
├── requirements.txt
│
├── load_mongo_kz.py
├── load_redis_kz.py
├── load_hbase_kz.py
├── test_connections.py
│
├── mongo_queries.ipynb
├── redis_queries.ipynb
├── hbase_queries.ipynb
│
└── Laboratorio02_TuNombre.pdf
    ├── Introducción
    ├── Explicación MongoDB
    ├── Explicación Redis
    ├── Explicación HBase
    ├── Resultados (con capturas)
    └── Conclusiones
```

---

## 🚀 COMANDO RÁPIDO PARA EJECUTAR TODO

Una vez que tengas conda activado:

```bash
# Activar entorno
conda activate lab02

# Instalar dependencias
pip install -r requirements.txt

# Verificar conexiones
python test_connections.py

# Cargar datos (esperar que cada uno termine antes de ejecutar el siguiente)
python load_mongo_kz.py
python load_redis_kz.py
python load_hbase_kz.py

# Iniciar Jupyter
jupyter lab
```

¡Éxito! 🎉
