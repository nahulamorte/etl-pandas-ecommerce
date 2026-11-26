# E-Commerce ETL con Pandas

Pipeline de ingeniería de datos para procesar transacciones de comercio electrónico utilizando **Pandas** y almacenamiento en formato **Parquet**.

## Arquitectura del Proyecto

```text
etl-pandas-ecommerce/
├── data/
│   ├── raw/             # Datos crudos de entrada
│   └── processed/       # Datos procesados y limpios (Parquet)
├── src/
│   ├── __init__.py
│   ├── extract.py       # Lectura e inspección
│   ├── transform.py     # Limpieza y vectorización
│   └── load.py          # Almacenamiento optimizado
├── main.py              # Orquestador del pipeline
├── requirements.txt     # Dependencias del proyecto
└── README.md
```
