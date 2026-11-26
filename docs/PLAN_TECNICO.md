# Plan de Implementación: Proyecto 1 - E-Commerce Analytics Pipeline con Pandas

## Objetivo y Contexto

Construir un pipeline de Ingeniería de Datos modular en Python utilizando **Pandas** para procesar y enriquecer transacciones de comercio electrónico (`orders_raw.csv`), pasando de la ejecución imperativa en Python nativo (loops `for` y diccionarios) a la **computación vectorizada en memoria**, exportando el resultado optimizado a formato columnar **Parquet**.

Este proyecto es el primero de una serie de 3 proyectos progresivos que preparan las bases para el Proyecto Final: *Analítica del Año de Boca Juniors*.

---

## Decisiones de Arquitectura y Revisión Requerida

> [!IMPORTANT]
> **Enfoque Pedagógico Senior & Junior**: El objetivo no es que el asistente escriba todo el código de un solo golpe, sino que avancemos paso a paso: el Senior explica los conceptos clave de Pandas y define los contratos de entrada/salida de cada función, el Junior escribe la implementación, y el Senior realiza la revisión de código (Code Review) antes de commitear.

> [!NOTE]
> **Formato de Almacenamiento**: Usaremos **Apache Parquet** (`pyarrow`) para la capa procesada (`data/processed/orders_clean.parquet`). Parquet es el formato estándar en Data Lakes por su compresión columnar y preservación estricta de esquemas y tipos de datos.

---

## Preguntas Abiertas y Reglas de Negocio

> [!TIP]
> 1. **Manejo de Devoluciones (Cantidades negativas)**: En el dataset crudo hay registros con `quantity = -1`. Se filtran del dataset principal de ventas limpias y se contabilizan en el reporte.
> 2. **Valores nulos en país**: Para `customer_country` vacíos, se imputa `"Desconocido"` ya que no invalida el importe económico de la transacción.

---

## Arquitectura del Pipeline

```mermaid
flowchart TD
    A["data/raw/orders_raw.csv"] --> B["src/extract.py<br>(read_csv + Diagnóstico Inicial)"]
    B --> C["src/transform.py<br>(Vectorización, dtypes, nulos, .str)"]
    C --> D["src/analyze.py<br>(groupby, agg, métricas ejecutivas)"]
    C --> E["src/load.py<br>(to_parquet con PyArrow)"]
    B & C & D & E --> F["main.py<br>(Orquestador del Pipeline)"]
```

---

## Cambios Propuestos por Componente

### 1. Ingesta y Diagnóstico: `src/extract.py`
Lectura de datos crudos utilizando `pd.read_csv()` y diagnóstico preventivo de calidad.

* **Función**: `extract_orders(filepath: str) -> pd.DataFrame`
* **Conceptos clave de Pandas**:
  * `pd.read_csv(filepath)`: carga optimizada.
  * `.shape`: dimensiones de la matriz.
  * `.info()`: memoria y tipado preliminar.
  * `.isna().sum()`: mapa de calor de valores faltantes.
  * `.head()`: inspección visual de las primeras muestras.

---

### 2. Transformación y Limpieza Vectorizada: `src/transform.py`
Módulo central del pipeline donde aplicamos reglas de negocio sin recurrir a bucles `for`.

* **Función principal**: `transform_orders(df: pd.DataFrame) -> pd.DataFrame`
* **Operaciones vectorizadas a dominar**:
  1. **Conversión temporal**: `pd.to_datetime(df['order_date'], format='mixed')` (soporta múltiples formatos de fecha).
  2. **Normalización de texto**: `df['customer_country'].str.strip().str.title()` y `df['product_name'].str.strip()`.
  3. **Manejo de nulos**:
     * Imputación: `.fillna({'customer_country': 'Desconocido', 'payment_method': 'No especificado'})`.
     * Descarte de filas críticas: `.dropna(subset=['product_name', 'unit_price', 'quantity'])`.
  4. **Filtros booleanos / Reglas de negocio**:
     * `df[df['quantity'] > 0]`: exclusión de cantidades erróneas o negativas.
  5. **Columnas calculadas vectorizadas**:
     * `subtotal = df['unit_price'] * df['quantity']`
     * `discount_amount = subtotal * df['discount_percent']`
     * `total_amount = (subtotal - discount_amount).round(2)`
  6. **Extracción de partes temporales**:
     * `df['order_month'] = df['order_date'].dt.to_period('M')`
     * `df['day_of_week'] = df['order_date'].dt.day_name()`

---

### 3. Métricas y Análisis de Negocio: `src/analyze.py`
Generación de agregaciones analíticas para responder preguntas del negocio.

* **Función**: `generate_kpis(df: pd.DataFrame) -> dict`
* **Conceptos clave de Pandas**:
  * `df.groupby('category').agg(...)`: agregaciones compuestas (facturación total, unidades vendidas, ticket promedio).
  * `df.groupby('customer_country')['total_amount'].sum().sort_values(ascending=False)`: top mercados por ingresos.
  * Métricas globales: Total Facturado, Ticket Promedio, Transacciones Válidas.

---

### 4. Carga y Persistencia: `src/load.py`
Exportación de los datos limpios y enriquecidos a formatos de producción.

* **Función**: `save_to_parquet(df: pd.DataFrame, output_path: str) -> None`
* **Conceptos clave de Pandas**:
  * `df.to_parquet(output_path, engine='pyarrow', index=False)`
  * Comparación de tamaño y velocidad vs `to_csv()`.

---

### 5. Orquestador: `main.py`
Punto de entrada unificado que coordina el flujo ETL completo y mide tiempos de ejecución.

* Orquesta: Extract -> Transform -> Analyze -> Load.
* Imprime resumen ejecutivo en consola.

---

## Plan de Verificación

### Pruebas de Ejecución
1. **Ejecución unitaria del módulo extract**:
   ```bash
   python -m src.extract
   ```
   *Verificar que cargue 200 filas y reporte los nulos esperados.*

2. **Ejecución unitaria del módulo transform**:
   ```bash
   python -m src.transform
   ```
   *Verificar que `order_date` sea `datetime64`, que no queden nulos críticos, y que la columna `total_amount` esté correctamente calculada.*

3. **Ejecución de punta a punta (End-to-End)**:
   ```bash
   python main.py
   ```
   *Verificar que se genere `data/processed/orders_clean.parquet` y que pueda ser leído sin pérdida de tipos.*

### Verificación Manual
* Inspección de tipos finales y comparación del peso en disco entre el CSV crudo y el Parquet generado.
