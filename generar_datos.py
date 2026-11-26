"""
Script generador de datos crudos para el proyecto de E-Commerce ETL.
Simula un archivo CSV proveniente de un sistema transaccional con datos reales:
- Inconsistencias de texto (espacios, mayúsculas/minúsculas).
- Valores nulos (NaN) para practicar imputación y descarte.
- Fechas en texto para practicar conversión temporal.
- Registros anómalos (cantidades negativas, precios nulos).
"""

import csv
import random
from datetime import datetime, timedelta
import os

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "data", "raw", "orders_raw.csv")

PRODUCTOS = [
    ("Laptop Pro 15", "Electrónica", 1250.00),
    ("Teclado Mecánico RGB", "Periféricos", 85.50),
    ("Mouse Inalámbrico", "Periféricos", 32.00),
    ("Monitor 4K 27\"", "Electrónica", 450.00),
    ("Auriculares Noise-Cancelling", "Audio", 199.99),
    ("Cable USB-C 2m", "Accesorios", 12.50),
    ("Silla Ergonómica", "Mobiliario", 320.00),
    ("Webcam HD 1080p", "Video", 65.00),
    ("Soporte para Laptop", "Accesorios", 28.00),
    ("Parlante Bluetooth", "Audio", 75.00),
]

PAISES = [" Argentina ", "argentina", "ARGENTINA", "España", "españa", "México", "méxico", "Chile", "Colombia", ""]
METODOS_PAGO = ["Credit Card", "Debit Card", "PayPal", "Mercado Pago", "Crypto", None]


def generar_datos_prueba(n_registros=150):
    registros = []
    fecha_base = datetime(2026, 1, 1)

    for i in range(1, n_registros + 1):
        order_id = f"ORD-{1000 + i}"
        dias_offset = random.randint(0, 180)
        segundos_offset = random.randint(0, 86400)
        fecha = fecha_base + timedelta(days=dias_offset, seconds=segundos_offset)
        # Formateo de fecha variable
        if i % 15 == 0:
            order_date = fecha.strftime("%d/%m/%Y %H:%M")
        else:
            order_date = fecha.strftime("%Y-%m-%d %H:%M:%S")

        customer_id = f"CUST-{random.randint(100, 140)}"
        country = random.choice(PAISES)

        prod_info = random.choice(PRODUCTOS)
        # Simular productos nulos o desconocidos
        if i % 25 == 0:
            product_name = None
            category = None
            unit_price = None
        else:
            product_name = prod_info[0]
            category = prod_info[1]
            unit_price = prod_info[2]

        # Simular cantidades anómalas o nulas
        if i % 30 == 0:
            quantity = None
        elif i % 40 == 0:
            quantity = -1  # Devolución / error
        else:
            quantity = random.randint(1, 6)

        payment_method = random.choice(METODOS_PAGO)
        discount = round(random.choice([0.0, 0.05, 0.10, 0.15, 0.20]), 2)

        registros.append({
            "order_id": order_id,
            "order_date": order_date,
            "customer_id": customer_id,
            "customer_country": country,
            "product_name": product_name,
            "category": category,
            "unit_price": unit_price,
            "quantity": quantity,
            "payment_method": payment_method,
            "discount_percent": discount
        })

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(registros[0].keys()))
        writer.writeheader()
        writer.writerows(registros)

    print(f"Archivo generado exitosamente en: {OUTPUT_PATH}")
    print(f"Total registros generados: {len(registros)}")


if __name__ == "__main__":
    generar_datos_prueba(200)
