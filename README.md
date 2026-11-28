# E-Commerce Analytics ETL Pipeline con Pandas

Pipeline integral de **Ingeniería de Datos** desarrollado en Python para procesar, transformar y analizar transacciones de comercio electrónico a gran velocidad. El sistema reemplaza la ejecución iterativa tradicional por **computación vectorizada en memoria con Pandas**, aplicando reglas de negocio estrictas, aislando anomalías y exportando resultados tanto a almacenamiento columnar de alto rendimiento (**Apache Parquet**) como a reportes ejecutivos en **JSON**.

---

## 🚀 Características Principales

* **Extracción Robusta (Extract):**
  * Ingesta automatizada de archivos planos (CSV) mediante `pd.read_csv()`.
  * Manejo dinámico e independiente del sistema operativo para rutas con `pathlib.Path`.
  * Diagnóstico preventivo de calidad del dato (conteo de nulos con `.isna().sum()`, dimensiones y tipado preliminar).

* **Transformación y Limpieza Vectorizada (Transform):**
  * **Cero bucles `for`**: procesamiento en lote sobre columnas completas ejecutado en C/C++.
  * **Inmutabilidad y programación defensiva**: operaciones sobre copias independientes (`df.copy()`) evitando `SettingWithCopyWarning`.
  * **Normalización de texto**: saneamiento de espacios y formato título (`.str.strip().str.title()`).
  * **Política de calidad de datos**:
    * *Atributos descriptivos*: imputación segura (`.fillna()`) para no perder ventas válidas.
    * *Campos críticos*: descarte estricto (`.dropna()`) de filas sin producto, precio o cantidad.
    * *Filtros de rango*: aislamiento de devoluciones y anomalías numéricas (`quantity > 0`).
  * **Ingeniería de características financieras y temporales**: cálculo vectorizado de `subtotal`, `discount_amount`, `total_amount` con redondeo contable, y extracción de `order_month` y `day_name` vía `.dt`.

* **Capa Analítica y de Negocio (Analyze):**
  * Implementación del patrón *Split-Apply-Combine* usando `df.groupby()`.
  * **Named Aggregations**: cálculo simultáneo de facturación total, volumen de unidades vendidas y ticket promedio.
  * Análisis de rankings (Top Mercados por facturación) y evolución cronológica mensual.

* **Carga y Almacenamiento Columnar (Load):**
  * **Apache Parquet (`pyarrow`)**: persistencia en formato columnar que reduce el espacio en disco en más de un 31% y preserva de forma nativa los tipos de datos (fechas reales y números de precisión).
  * **Serialización JSON**: exportación de los DataFrames analíticos a listas de registros (`orient='records'`) para consumo directo en APIs o dashboards.

---

## 🏗️ Arquitectura del Pipeline

```mermaid
flowchart LR
    subgraph INGESTION ["1. Ingesta"]
        RAW["data/raw/orders_raw.csv<br>(200 registros)"]
    end

    subgraph PIPELINE ["2. Procesamiento Modular (src/)"]
        EXT["src/extract.py<br>pd.read_csv + Diagnóstico"]
        TRF["src/transform.py<br>Vectorización, Saneamiento & Fechas"]
        ANZ["src/analyze.py<br>KPIs, Groupby & Aggregations"]
        LOD["src/load.py<br>Parquet & JSON Writers"]
    end

    subgraph STORAGE ["3. Capa Procesada"]
        PARQUET[("orders_clean.parquet<br>Almacenamiento Columnar")]
        JSON[("reporte_kpis.json<br>Capa Semántica / BI")]
    end

    RAW --> EXT --> TRF --> ANZ
    TRF --> LOD --> PARQUET
    ANZ --> LOD --> JSON
```

---

## 📂 Estructura del Proyecto

```text
etl-pandas-ecommerce/
├── data/
│   ├── raw/                  # Datos crudos de entrada (Inmutables)
│   │   ├── .gitkeep
│   │   └── orders_raw.csv
│   └── processed/            # Resultados limpios y analíticos (Ignorados en Git)
│       ├── .gitkeep
│       ├── orders_clean.parquet
│       └── reporte_kpis.json
├── docs/
│   └── PLAN_TECNICO.md       # Documento de arquitectura técnica y diseño
├── src/                      # Módulos reutilizables de la tubería
│   ├── __init__.py
│   ├── extract.py            # Lectura e inspección exploratoria
│   ├── transform.py          # Limpieza, validación y cálculos vectorizados
│   ├── analyze.py            # Agregaciones, métricas y reportes de negocio
│   └── load.py               # Persistencia en Parquet y JSON
├── generar_datos.py          # Generador de mock data con anomalías controladas
├── main.py                   # Orquestador del pipeline end-to-end
├── requirements.txt          # Dependencias de producción fijadas
├── .gitignore                # Reglas de exclusión de Git
└── README.md                 # Documentación del proyecto
```

---

## 📊 Métricas de Negocio Generadas

Al ejecutarse, el pipeline genera automáticamente un reporte ejecutivo consolidado:

### 1. KPIs Globales
* **Facturación Total:** `$141,585.24`
* **Ticket Promedio:** `$769.48`
* **Transacciones Válidas:** `184` (de 200 órdenes procesadas, 16 descartadas por datos corruptos)

### 2. Rendimiento por Categoría de Producto
| Categoría | Facturación Total | Unidades Vendidas | Ticket Promedio |
| :--- | :---: | :---: | :---: |
| **Electrónica** | $94,082.50 | 123 | $2,475.86 |
| **Audio** | $17,299.27 | 121 | $480.54 |
| **Mobiliario** | $15,824.00 | 57 | $1,054.93 |
| **Periféricos** | $7,637.60 | 146 | $200.99 |
| **Video** | $4,576.00 | 77 | $190.67 |
| **Accesorios** | $2,165.87 | 110 | $65.63 |

---

## ⚡ Benchmarks de Calidad y Rendimiento

| Dimensión | Entrada Cruda (CSV) | Salida Limpia (Parquet) | Impacto / Beneficio |
| :--- | :---: | :---: | :--- |
| **Volumen de Filas** | 200 | 184 | 16 registros anómalos eliminados |
| **Calidad de Datos** | 65 valores nulos | **0 valores nulos** | 100% consistencia de tipos |
| **Espacio en Disco** | 19.17 KB | **13.18 KB** | **-31.2% de reducción** |
| **Tiempo de Pipeline** | - | **~0.21 segundos** | Procesamiento en memoria de alta velocidad |

---

## 🛠️ Requisitos e Instalación

### Requisitos Previos
* Python 3.10 o superior instalado.

### Instalación en 3 Pasos

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU_USUARIO/etl-pandas-ecommerce.git
   cd etl-pandas-ecommerce
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   # En Windows:
   python -m venv .venv
   .venv\Scripts\activate

   # En Linux / macOS:
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 Uso

1. *(Opcional)* Si deseas generar un nuevo dataset crudo de prueba:
   ```bash
   python generar_datos.py
   ```

2. **Ejecutar el pipeline completo:**
   ```bash
   python main.py
   ```

3. **Ejecutar módulos individuales para pruebas:**
   ```bash
   python -m src.extract
   python -m src.transform
   python -m src.analyze
   python -m src.load
   ```

---

## 📄 Licencia

Este proyecto fue desarrollado con fines educativos y de portfolio profesional bajo la licencia MIT.
