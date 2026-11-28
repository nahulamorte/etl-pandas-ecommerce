import time
from src.extract import extract_order
from src.transform import transform_orders
from src.analyze import generate_business_report
from src.load import save_to_parquet, save_report_to_json


def main():
    print("=" * 60)
    print("  INICIANDO PIPELINE ETL E-COMMERCE CON PANDAS")
    print("=" * 60)

    start_time = time.time()

    # 1. Extracción de datos
    print("\n[1/4] Extrayendo datos crudos...")
    df_raw = extract_order()

    # 2. Transformación de datos
    print("\n[2/4] Limpiando y transformando datos...")
    df_clean = transform_orders(df_raw)

    # 3. Análisis de datos
    print("\n[3/4] Generando métricas y KPIs de negocio...")
    report = generate_business_report(df_clean)

    # 4. Guardar resultados
    print("\n[4/4] Guardando resultados (Parquet y JSON)...")
    save_to_parquet(df_clean)
    save_report_to_json(report)

    end_time = time.time()
    elapsed = end_time - start_time

    # Resumen Ejecutivo Final
    print("\n" + "=" * 60)
    print("  RESUMEN EJECUTIVO DEL PIPELINE")
    print("=" * 60)
    print(f"  • Registros iniciales: {len(df_raw)}")
    print(f"  • Registros limpios:    {len(df_clean)}")
    print(f"  • Facturación total:   ${report['global']['facturacion_total']:,.2f}")
    print(f"  • Ticket promedio:     ${report['global']['ticket_medio']:,.2f}")
    print(f"  • Total de órdenes:    {report['global']['total_ordenes']}")
    print(f"  • Tiempo de ejecución: {elapsed:.2f} segundos")
    print("=" * 60)
    print("  PIPELINE COMPLETADO CON ÉXITO")
    print("=" * 60)


if __name__ == "__main__":
    main()
