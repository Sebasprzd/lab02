# ✅ CHECKLIST RÁPIDO - LAB02

Imprime o ten este checklist a mano mientras trabajas.

---

## 🚀 PREPARACIÓN

- [ ] Docker Desktop está abierto y corriendo
- [ ] Anaconda PowerShell Prompt abierto
- [ ] Navegado a: `C:\Users\Estudiante\Documents\lab02`
- [ ] Entorno activado: `conda activate lab02`
- [ ] Dependencias instaladas: `pip install -r requirements.txt`

---

## 🔌 VERIFICACIÓN

- [ ] Ejecutado: `docker compose ps` (4 contenedores UP)
- [ ] Ejecutado: `python test_connections.py` (3 ✅)
- [ ] HBase Web UI abierto: http://localhost:16010

---

## 📥 CARGA DE DATOS

- [ ] MongoDB cargado: `python load_mongo_kz.py` (~5 min)
- [ ] Redis cargado: `python load_redis_kz.py` (~7 min)
- [ ] HBase cargado: `python load_hbase_kz.py` (~15 min)

**Verificación:**
- [ ] MongoDB: `docker exec -it lab_mongo mongosh --eval "use ecommerce_db; db.purchases.countDocuments()"`
- [ ] Redis: `docker exec -it lab_redis redis-cli DBSIZE`
- [ ] HBase: http://localhost:16010 (ver tabla `purchases`)

---

## 📊 NOTEBOOKS

- [ ] Jupyter iniciado: `jupyter lab`
- [ ] `mongo_queries.ipynb` ejecutado completo
- [ ] `redis_queries.ipynb` ejecutado completo
- [ ] `hbase_queries.ipynb` ejecutado completo

**Verificar en cada notebook:**
- [ ] Pregunta 1: Tabla + Gráfico
- [ ] Pregunta 2: Tabla + Gráfico
- [ ] Pregunta 3: Tabla + Gráfico

---

## 📸 CAPTURAS (18 total)

### Docker (2)
- [ ] `docker compose ps`
- [ ] HBase Web UI (http://localhost:16010)

### Verificación (1)
- [ ] Salida de `test_connections.py`

### Carga de Datos (3)
- [ ] Salida final de `load_mongo_kz.py`
- [ ] Salida final de `load_redis_kz.py`
- [ ] Salida final de `load_hbase_kz.py`

### Consultas Nativas (3)
- [ ] MongoDB shell (agregación de categorías)
- [ ] Redis CLI (ZREVRANGE commands)
- [ ] HBase Web UI (tabla purchases)

### Notebooks (9)
- [ ] MongoDB - Pregunta 1 (categoría más vendida)
- [ ] MongoDB - Pregunta 2 (marca con más ingresos)
- [ ] MongoDB - Pregunta 3 (mes con más ventas)
- [ ] Redis - Pregunta 1
- [ ] Redis - Pregunta 2
- [ ] Redis - Pregunta 3
- [ ] HBase - Pregunta 1
- [ ] HBase - Pregunta 2
- [ ] HBase - Pregunta 3

---

## 📄 DOCUMENTO PDF

- [ ] Portada con título y nombre
- [ ] Índice
- [ ] Introducción al laboratorio
- [ ] Explicación de MongoDB (qué es, ventajas, uso)
- [ ] Explicación de Redis (qué es, ventajas, uso)
- [ ] Explicación de HBase (qué es, ventajas, uso)
- [ ] Sección de Docker (capturas y explicación)
- [ ] Sección de Carga de Datos (capturas)
- [ ] Sección de Consultas Nativas (capturas + código)
- [ ] Sección de Resultados (9 gráficos con interpretación)
- [ ] Comparación entre las 3 bases de datos
- [ ] Conclusiones
- [ ] Bibliografía/Referencias

---

## 📦 ARCHIVOS ZIP

- [ ] Carpeta creada: `lab02_entrega`
- [ ] Copiado: `docker-compose.yml`
- [ ] Copiado: `requirements.txt`
- [ ] Copiado: `load_mongo_kz.py`
- [ ] Copiado: `load_redis_kz.py`
- [ ] Copiado: `load_hbase_kz.py`
- [ ] Copiado: `test_connections.py`
- [ ] Copiado: `mongo_queries.ipynb`
- [ ] Copiado: `redis_queries.ipynb`
- [ ] Copiado: `hbase_queries.ipynb`
- [ ] Incluido: PDF final
- [ ] Comprimido todo en: `lab02_[TuNombre].zip`

---

## ✅ VERIFICACIÓN FINAL

- [ ] ZIP pesa menos de 50 MB (sin el dataset)
- [ ] PDF se abre correctamente
- [ ] Todas las capturas son legibles
- [ ] Los 3 notebooks están dentro del ZIP
- [ ] El ZIP se descomprime sin errores
- [ ] Nombre del archivo: `lab02_[TuNombre].zip`

---

## 🎓 LISTO PARA ENTREGAR

- [ ] Entregado en la plataforma del curso
- [ ] Fecha de entrega verificada
- [ ] Copia de respaldo guardada

---

**Tiempo Total Estimado:** 1-2 horas  
**Dificultad:** Media  
**Estado:** ✅ Todo preparado

---

## 🆘 EN CASO DE PROBLEMAS

**Error con conda:**
→ Ver `DIAGNOSTICO_COMPLETO.md` sección "Paso 1"

**Error en carga de datos:**
→ Ver `GUIA_EJECUCION.md` sección "Solución de Problemas"

**Error en notebooks:**
→ Verificar que las 3 bases de datos tengan datos

**Pregunta técnica:**
→ Revisar `README.md` o `COMO_COMPROBAR.md`

---

**¡Buena suerte! 🚀**
