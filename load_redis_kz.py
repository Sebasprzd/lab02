"""
Script para cargar datos de eCommerce en Redis
Dataset: kz.csv (eCommerce behavior data)
Adaptado para el dataset con columnas: event_time, order_id, product_id, category_code, brand, price, user_id
"""

import pandas as pd
import redis
import sys
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
import os


def count_csv_rows(csv_file):
    """Contar filas del CSV (sin cabecera) para mostrar progreso real."""
    with open(csv_file, 'r', encoding='utf-8', errors='ignore') as file_handle:
        return max(sum(1 for _ in file_handle) - 1, 0)


def prepare_chunk(chunk):
    """Normalizar un chunk del dataset al esquema esperado."""
    rename_map = {
        'order_id': 'InvoiceNo',
        'product_id': 'StockCode',
        'category_code': 'Category',
        'brand': 'Brand',
        'price': 'UnitPrice',
        'user_id': 'CustomerID'
    }

    chunk = chunk.rename(columns=rename_map)
    chunk['Quantity'] = 1.0
    chunk['Brand'] = chunk['Brand'].fillna('No Brand')
    chunk['Category'] = chunk['Category'].fillna('Uncategorized')

    if 'event_time' in chunk.columns:
        parsed_dates = pd.to_datetime(chunk['event_time'], errors='coerce', utc=True)
        chunk['InvoiceDate'] = parsed_dates.astype(str)
        chunk['event_ts'] = (parsed_dates.view('int64') / 1_000_000_000).where(parsed_dates.notna(), other=None)
    else:
        chunk['InvoiceDate'] = ''
        chunk['event_ts'] = None

    required_columns = ['InvoiceNo', 'StockCode', 'Category', 'Brand', 'UnitPrice', 'CustomerID', 'Quantity', 'InvoiceDate', 'event_ts']
    for column_name in required_columns:
        if column_name not in chunk.columns:
            chunk[column_name] = ''

    return chunk[required_columns]


def process_redis_chunk(records, start_index, redis_kwargs, pipeline_batch_size=2000):
    """Cargar un chunk de registros en Redis usando pipeline y agregaciones locales."""
    redis_client = redis.Redis(**redis_kwargs)
    pipeline = redis_client.pipeline(transaction=False)

    category_totals = {}
    brand_revenue_totals = {}
    command_count = 0

    for offset, row in enumerate(records):
        purchase_index = start_index + offset
        purchase_id = f"purchase:{purchase_index}"

        category = str(row[2]) if pd.notna(row[2]) else 'Uncategorized'
        brand = str(row[3]) if pd.notna(row[3]) else 'No Brand'

        try:
            unit_price = float(row[4]) if pd.notna(row[4]) else 0.0
        except (TypeError, ValueError):
            unit_price = 0.0

        quantity = 1.0
        event_ts = row[8]

        purchase_data = {
            'InvoiceNo': '' if pd.isna(row[0]) else str(row[0]),
            'StockCode': '' if pd.isna(row[1]) else str(row[1]),
            'Category': category,
            'Brand': brand,
            'UnitPrice': str(unit_price),
            'CustomerID': '' if pd.isna(row[5]) else str(row[5]),
            'Quantity': '1',
            'InvoiceDate': '' if pd.isna(row[7]) else str(row[7])
        }

        pipeline.hset(purchase_id, mapping=purchase_data)
        pipeline.sadd(f"category:{category}", purchase_id)
        pipeline.sadd(f"brand:{brand}", purchase_id)
        if event_ts is not None and pd.notna(event_ts):
            pipeline.zadd('purchases_by_date', {purchase_id: float(event_ts)})

        category_totals[category] = category_totals.get(category, 0.0) + quantity
        brand_revenue_totals[brand] = brand_revenue_totals.get(brand, 0.0) + (unit_price * quantity)

        command_count += 4
        if command_count >= pipeline_batch_size:
            pipeline.execute()
            command_count = 0

    for category, total_quantity in category_totals.items():
        pipeline.zincrby('category_sales', total_quantity, category)
    for brand, total_revenue in brand_revenue_totals.items():
        pipeline.zincrby('brand_revenue', total_revenue, brand)

    pipeline.execute()
    return len(records)

def connect_to_redis():
    """Conectar a Redis"""
    try:
        r = redis.Redis(host='localhost', port=6379, decode_responses=True)
        r.ping()
        print("✓ Conexión exitosa a Redis")
        return r
    except Exception as e:
        print(f"✗ Error conectando a Redis: {e}")
        sys.exit(1)

def load_data_to_redis(csv_file, r):
    """Cargar datos desde CSV a Redis"""
    try:
        print(f"Leyendo archivo {csv_file}...")
        total_rows = count_csv_rows(csv_file)
        print(f"✓ Registros detectados (aprox): {total_rows}")

        print("\nLimpiando base de datos Redis...")
        r.flushdb()
        print("✓ Base de datos Redis limpiada")

        worker_count = max(2, min(8, (os.cpu_count() or 4)))
        read_chunk_size = 25_000
        print(f"\nCargando datos en Redis con {worker_count} hilos y chunks de {read_chunk_size}...")

        redis_kwargs = {
            'host': 'localhost',
            'port': 6379,
            'decode_responses': True
        }

        futures = []
        submitted = 0
        processed = 0
        max_in_flight = worker_count * 2

        with ThreadPoolExecutor(max_workers=worker_count) as executor:
            for raw_chunk in pd.read_csv(csv_file, chunksize=read_chunk_size):
                prepared_chunk = prepare_chunk(raw_chunk)
                records = list(prepared_chunk.itertuples(index=False, name=None))
                future = executor.submit(process_redis_chunk, records, submitted, redis_kwargs)
                futures.append(future)
                submitted += len(records)

                if len(futures) >= max_in_flight:
                    done_future = futures.pop(0)
                    processed += done_future.result()
                    print(f"  Procesados {processed}/{total_rows if total_rows else submitted} registros...")

            for future in as_completed(futures):
                processed += future.result()
                print(f"  Procesados {processed}/{total_rows if total_rows else submitted} registros...")

        print(f"\n✓ {processed} registros cargados exitosamente en Redis")
        
        # Mostrar estadísticas
        print("\n" + "="*60)
        print("ESTADÍSTICAS FINALES")
        print("="*60)
        print(f"Total de compras almacenadas: {sum(1 for _ in r.scan_iter('purchase:*'))}")
        print(f"Total de categorías: {sum(1 for _ in r.scan_iter('category:*'))}")
        print(f"Total de marcas: {sum(1 for _ in r.scan_iter('brand:*'))}")
        print(f"Total de claves en Redis: {r.dbsize()}")
        
        # Mostrar top 5 categorías
        print("\n" + "="*60)
        print("TOP 5 CATEGORÍAS POR CANTIDAD VENDIDA")
        print("="*60)
        top_categories = r.zrevrange('category_sales', 0, 4, withscores=True)
        if top_categories:
            for i, (category, count) in enumerate(top_categories, 1):
                print(f"{i}. {category}: {int(count)} unidades")
        
        # Mostrar top 5 marcas por ingresos
        print("\n" + "="*60)
        print("TOP 5 MARCAS POR INGRESOS")
        print("="*60)
        top_brands = r.zrevrange('brand_revenue', 0, 4, withscores=True)
        if top_brands:
            for i, (brand, revenue) in enumerate(top_brands, 1):
                print(f"{i}. {brand}: ${revenue:,.2f}")
        
    except FileNotFoundError:
        print(f"✗ Error: El archivo {csv_file} no existe")
        print(f"Por favor verifica la ruta del archivo CSV")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error cargando datos: {e}")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    # Nombre del archivo CSV
    csv_file = "data/kz.csv"
    
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    
    print("="*60)
    print("CARGANDO DATOS A REDIS")
    print("="*60)
    print(f"Dataset: {csv_file}\n")
    
    # Conectar y cargar datos
    r = connect_to_redis()
    load_data_to_redis(csv_file, r)
    
    print("\n" + "="*60)
    print("✓ PROCESO COMPLETADO EXITOSAMENTE!")
    print("="*60)
    print("\nPróximos pasos:")
    print("1. Ejecutar: python load_hbase_kz.py")
    print("2. Iniciar: jupyter lab")
    print()
