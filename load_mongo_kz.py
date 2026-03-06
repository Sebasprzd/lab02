"""
Script para cargar datos de eCommerce en MongoDB
Dataset: kz.csv (eCommerce behavior data)
Adaptado para el dataset con columnas: event_time, order_id, product_id, category_code, brand, price, user_id
"""

import pandas as pd
from pymongo import MongoClient
from datetime import datetime
import sys

def connect_to_mongo():
    """Conectar a MongoDB"""
    try:
        client = MongoClient('mongodb://localhost:27017/')
        db = client['ecommerce_db']
        collection = db['purchases']
        print("✓ Conexión exitosa a MongoDB")
        return collection
    except Exception as e:
        print(f"✗ Error conectando a MongoDB: {e}")
        sys.exit(1)

def load_data_to_mongo(csv_file, collection):
    """Cargar datos desde CSV a MongoDB"""
    try:
        # Leer el CSV
        print(f"Leyendo archivo {csv_file}...")
        df = pd.read_csv(csv_file)
        print(f"✓ Archivo leído: {len(df)} registros")
        print(f"✓ Columnas: {list(df.columns)}")
        
        # Adaptar columnas al formato esperado
        print("\nAdaptando estructura de datos...")
        
        # Convertir event_time a InvoiceDate
        if 'event_time' in df.columns:
            df['InvoiceDate'] = pd.to_datetime(df['event_time'], errors='coerce')
            df = df.drop('event_time', axis=1)
        
        # Renombrar columnas para compatibilidad
        rename_map = {
            'order_id': 'InvoiceNo',
            'product_id': 'StockCode',
            'category_code': 'Category',
            'brand': 'Brand',
            'price': 'UnitPrice',
            'user_id': 'CustomerID'
        }
        
        df = df.rename(columns=rename_map)
        
        # Agregar cantidad (asumir 1 por evento)
        df['Quantity'] = 1
        
        # Agregar descripción (opcional)
        df['Description'] = df['Category'].fillna('Unknown Product')
        
        # Agregar país (opcional)
        df['Country'] = 'Unknown'
        
        # Limpiar valores nulos en Brand
        df['Brand'] = df['Brand'].fillna('No Brand')
        df['Category'] = df['Category'].fillna('Uncategorized')
        
        # Eliminar duplicados
        df = df.drop_duplicates()
        
        print(f"✓ Datos adaptados: {len(df)} registros únicos")
        print(f"✓ Nuevas columnas: {list(df.columns)}")
        
        # Convertir DataFrame a lista de diccionarios
        records = df.to_dict('records')
        
        # Limpiar la colección existente
        collection.delete_many({})
        print("✓ Colección limpiada")
        
        # Insertar datos en lotes para mejor rendimiento
        batch_size = 10000
        total = len(records)
        
        print("\nInsertando datos en MongoDB...")
        for i in range(0, total, batch_size):
            batch = records[i:i + batch_size]
            collection.insert_many(batch)
            print(f"  Insertados {min(i + batch_size, total)}/{total} registros...")
        
        print(f"\n✓ {total} registros insertados exitosamente en MongoDB")
        
        # Crear índices para mejorar rendimiento de consultas
        print("\nCreando índices...")
        collection.create_index([("InvoiceDate", 1)])
        collection.create_index([("Category", 1)])
        collection.create_index([("Brand", 1)])
        collection.create_index([("CustomerID", 1)])
        print("✓ Índices creados")
        
        # Mostrar estadísticas
        print("\n" + "="*60)
        print("ESTADÍSTICAS FINALES")
        print("="*60)
        print(f"Total de documentos: {collection.count_documents({})}")
        print(f"Categorías únicas: {len(df['Category'].unique())}")
        print(f"Marcas únicas: {len(df['Brand'].unique())}")
        print(f"Clientes únicos: {len(df['CustomerID'].unique())}")
        
        # Mostrar ejemplo de documento
        print("\n" + "="*60)
        print("EJEMPLO DE DOCUMENTO")
        print("="*60)
        sample = collection.find_one()
        if sample:
            for key, value in sample.items():
                if key != '_id':
                    print(f"{key}: {value}")
        
    except FileNotFoundError:
        print(f"✗ Error: El archivo {csv_file} no existe")
        print(f"Por favor verifica la ruta del archivo CSV")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error cargando datos: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    # Nombre del archivo CSV
    csv_file = "data/kz.csv"
    
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    
    print("="*60)
    print("CARGANDO DATOS A MONGODB")
    print("="*60)
    print(f"Dataset: {csv_file}\n")
    
    # Conectar y cargar datos
    collection = connect_to_mongo()
    load_data_to_mongo(csv_file, collection)
    
    print("\n" + "="*60)
    print("✓ PROCESO COMPLETADO EXITOSAMENTE!")
    print("="*60)
    print("\nPróximos pasos:")
    print("1. Ejecutar: python load_redis_kz.py")
    print("2. Ejecutar: python load_hbase_kz.py")
    print("3. Iniciar: jupyter lab")
    print()
