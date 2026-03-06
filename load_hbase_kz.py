"""
Script para cargar datos de eCommerce en Apache HBase
Dataset: kz.csv (eCommerce behavior data)
Adaptado para el dataset con columnas: event_time, order_id, product_id, category_code, brand, price, user_id
"""

import pandas as pd
import happybase
import sys
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
import os


def count_csv_rows(csv_file):
    """Contar filas del CSV (sin cabecera) para mostrar progreso real."""
    with open(csv_file, 'r', encoding='utf-8', errors='ignore') as file_handle:
        return max(sum(1 for _ in file_handle) - 1, 0)


def prepare_chunk(chunk):
    """Normalizar un chunk al esquema objetivo de HBase."""
    rename_map = {
        'order_id': 'InvoiceNo',
        'product_id': 'StockCode',
        'category_code': 'Category',
        'brand': 'Brand',
        'price': 'UnitPrice',
        'user_id': 'CustomerID'
    }

    chunk = chunk.rename(columns=rename_map)
    chunk['Quantity'] = 1
    chunk['Country'] = 'Unknown'
    chunk['Brand'] = chunk['Brand'].fillna('No Brand')
    chunk['Category'] = chunk['Category'].fillna('Uncategorized')

    if 'event_time' in chunk.columns:
        parsed_dates = pd.to_datetime(chunk['event_time'], errors='coerce', utc=True)
        chunk['InvoiceDate'] = parsed_dates.astype(str)
    else:
        chunk['InvoiceDate'] = ''

    required_columns = ['InvoiceNo', 'StockCode', 'Category', 'Brand', 'InvoiceDate', 'Quantity', 'UnitPrice', 'CustomerID', 'Country']
    for column_name in required_columns:
        if column_name not in chunk.columns:
            chunk[column_name] = ''

    return chunk[required_columns]


def process_hbase_chunk(records, start_index, table_name, host='localhost', port=9090, batch_size=2000):
    """Escribir un chunk en HBase usando una conexión por hilo y batch puts."""
    connection = None
    try:
        connection = happybase.Connection(host, port=port)
        table = connection.table(table_name)

        with table.batch(batch_size=batch_size) as batch:
            for offset, row in enumerate(records):
                row_key = f"row_{start_index + offset:08d}".encode()

                data = {
                    b'info:invoice_no': ('' if pd.isna(row[0]) else str(row[0])).encode(),
                    b'info:stock_code': ('' if pd.isna(row[1]) else str(row[1])).encode(),
                    b'info:category': ('' if pd.isna(row[2]) else str(row[2])).encode(),
                    b'info:brand': ('' if pd.isna(row[3]) else str(row[3])).encode(),
                    b'info:invoice_date': ('' if pd.isna(row[4]) else str(row[4])).encode(),
                    b'pricing:quantity': ('' if pd.isna(row[5]) else str(row[5])).encode(),
                    b'pricing:unit_price': ('' if pd.isna(row[6]) else str(row[6])).encode(),
                    b'customer:customer_id': ('' if pd.isna(row[7]) else str(row[7])).encode(),
                    b'customer:country': ('' if pd.isna(row[8]) else str(row[8])).encode()
                }
                batch.put(row_key, data)

        return len(records)
    finally:
        if connection:
            connection.close()

def connect_to_hbase():
    """Conectar a HBase via Thrift"""
    try:
        connection = happybase.Connection('localhost', port=9090)
        print("✓ Conexión exitosa a HBase")
        return connection
    except Exception as e:
        print(f"✗ Error conectando a HBase: {e}")
        print("Asegúrate de que el contenedor de HBase esté corriendo y Thrift esté activo en puerto 9090")
        print("Espera 1-2 minutos después de iniciar Docker si acabas de arrancar HBase")
        sys.exit(1)

def load_data_to_hbase(csv_file, connection):
    """Cargar datos desde CSV a HBase"""
    try:
        print(f"Leyendo archivo {csv_file}...")
        total_rows = count_csv_rows(csv_file)
        print(f"✓ Registros detectados (aprox): {total_rows}")
        
        # Nombre de la tabla
        table_name = 'purchases'
        
        # Eliminar tabla si existe
        print("\nPreparando tabla HBase...")
        try:
            if table_name.encode() in connection.tables():
                connection.delete_table(table_name, disable=True)
                print(f"✓ Tabla '{table_name}' eliminada")
        except:
            pass
        
        # Crear tabla con familias de columnas
        families = {
            'info': dict(),      # Información básica
            'pricing': dict(),   # Precios y cantidades
            'customer': dict()   # Información del cliente
        }
        
        connection.create_table(table_name, families)
        print(f"✓ Tabla '{table_name}' creada con familias: {list(families.keys())}")
        
        # Obtener referencia a la tabla
        table = connection.table(table_name)

        worker_count = max(2, min(6, (os.cpu_count() or 4)))
        read_chunk_size = 25_000
        print(f"\nCargando datos a HBase con {worker_count} hilos y chunks de {read_chunk_size}...")
        print("NOTA: HBase mejora mucho con batch + hilos; puede tardar varios minutos según tu PC")

        futures = []
        submitted = 0
        processed = 0
        max_in_flight = worker_count * 2

        with ThreadPoolExecutor(max_workers=worker_count) as executor:
            for raw_chunk in pd.read_csv(csv_file, chunksize=read_chunk_size):
                prepared_chunk = prepare_chunk(raw_chunk)
                records = list(prepared_chunk.itertuples(index=False, name=None))
                future = executor.submit(process_hbase_chunk, records, submitted, table_name)
                futures.append(future)
                submitted += len(records)

                if len(futures) >= max_in_flight:
                    done_future = futures.pop(0)
                    processed += done_future.result()
                    print(f"  Insertados {processed}/{total_rows if total_rows else submitted} registros...")

            for future in as_completed(futures):
                processed += future.result()
                print(f"  Insertados {processed}/{total_rows if total_rows else submitted} registros...")

        print(f"\n✓ {processed} registros insertados exitosamente en HBase")
        
        # Mostrar estadísticas
        print("\n" + "="*60)
        print("ESTADÍSTICAS FINALES")
        print("="*60)
        
        # Verificar registros (solo primeros 10 para no tardar)
        count = 0
        for _ in table.scan(limit=10):
            count += 1
        
        print(f"Tabla: {table_name}")
        print(f"Familias de columnas: {list(families.keys())}")
        print(f"Primeros registros verificados: {count}")
        print(f"Total de registros cargados: {processed}")
        
        # Mostrar ejemplo de registro
        print("\n" + "="*60)
        print("EJEMPLO DE REGISTRO")
        print("="*60)
        for key, data in table.scan(limit=1):
            print(f"Row Key: {key.decode()}")
            for col, value in data.items():
                col_name = col.decode()
                col_value = value.decode()
                print(f"  {col_name}: {col_value}")
        
        # Información adicional
        print("\n" + "="*60)
        print("ACCESO A HBASE WEB UI")
        print("="*60)
        print("Abre en tu navegador: http://localhost:16010")
        print("Allí podrás ver la tabla 'purchases' y sus detalles")
        
    except FileNotFoundError:
        print(f"✗ Error: El archivo {csv_file} no existe")
        print(f"Por favor verifica la ruta del archivo CSV")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error cargando datos: {e}")
        traceback.print_exc()
        sys.exit(1)
    finally:
        connection.close()

if __name__ == "__main__":
    # Nombre del archivo CSV
    csv_file = "data/kz.csv"
    
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    
    print("="*60)
    print("CARGANDO DATOS A HBASE")
    print("="*60)
    print(f"Dataset: {csv_file}\n")
    
    # Conectar y cargar datos
    connection = connect_to_hbase()
    load_data_to_hbase(csv_file, connection)
    
    print("\n" + "="*60)
    print("✓ PROCESO COMPLETADO EXITOSAMENTE!")
    print("="*60)
    print("\nPróximos pasos:")
    print("1. Verificar Web UI: http://localhost:16010")
    print("2. Iniciar: jupyter lab")
    print("3. Ejecutar notebooks de consultas")
    print()
