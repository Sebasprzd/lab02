"""
Script de verificación de conexiones a las bases de datos
Ejecutar ANTES de cargar datos para verificar que todo funciona
"""

print("=" * 60)
print("🔍 VERIFICACIÓN DE CONEXIONES - LAB02")
print("=" * 60)
print()

# Test MongoDB
print("1️⃣  Probando MongoDB (localhost:27017)...")
try:
    from pymongo import MongoClient
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
    info = client.server_info()
    print(f"   ✅ MongoDB conectado - Versión: {info['version']}")
except Exception as e:
    print(f"   ❌ MongoDB ERROR: {e}")
    print("   💡 Solución: docker compose restart mongodb")
print()

# Test Redis
print("2️⃣  Probando Redis (localhost:6379)...")
try:
    import redis
    r = redis.Redis(host='localhost', port=6379, decode_responses=True, socket_connect_timeout=5)
    pong = r.ping()
    info = r.info()
    print(f"   ✅ Redis conectado - Versión: {info['redis_version']}")
except Exception as e:
    print(f"   ❌ Redis ERROR: {e}")
    print("   💡 Solución: docker compose restart redis")
print()

# Test HBase
print("3️⃣  Probando HBase Thrift (localhost:9090)...")
try:
    import happybase
    connection = happybase.Connection('localhost', port=9090, timeout=10000)
    tables = connection.tables()
    print(f"   ✅ HBase conectado - Tablas disponibles: {len(tables)}")
    if tables:
        print(f"      Tablas: {[t.decode() for t in tables]}")
    connection.close()
except Exception as e:
    print(f"   ❌ HBase ERROR: {e}")
    print("   💡 Solución: docker compose restart hbase")
    print("   ⏳ Espera 60 segundos después del reinicio")
print()

print("=" * 60)
print("✅ VERIFICACIÓN COMPLETADA")
print("=" * 60)
print()
print("📝 Próximos pasos:")
print("1. Descarga el dataset de Kaggle: ecommerce_data.csv")
print("2. Ejecuta: python load_mongo.py")
print("3. Ejecuta: python load_redis.py")
print("4. Ejecuta: python load_hbase.py")
print("5. Inicia Jupyter: jupyter notebook")
print()
