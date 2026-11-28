import json
from pathlib import Path
import pandas as pd

#Rutas por defecto
BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_PARQUET_PATH = BASE_DIR / "data" / "processed" / "orders_clean.parquet"
DEFAULT_JSON_PATH = BASE_DIR / "data" / "processed" / "reporte_kpis.json"

def save_to_parquet(df: pd.DataFrame, output_path: Path | str = DEFAULT_PARQUET_PATH) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)  # Asegura que exista la carpeta

    df.to_parquet(path, engine="pyarrow", index=False)
    print(f"Archivo parquet guardado en: {path}")


def save_report_to_json(report: dict, output_path: Path | str = DEFAULT_JSON_PATH) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok= True)

    serializable_report = {
        "global": report["global"],
        "by_category": report["by_category"].to_dict(orient="records"),
        "top_countries": report["top_countries"].to_dict(orient="records"),
        "by_month": report["by_month"].to_dict(orient="records")
    }



    with open(path, 'w', encoding='utf-8') as f:
        json.dump(serializable_report, f, ensure_ascii=False, indent=2)





if __name__ == "__main__":
    from src.extract import extract_order
    from src.transform import transform_orders
    from src.analyze import generate_business_report

    print("--- [TEST] Ejecutando flujo completo en load.py ---")
    df_raw = extract_order()
    df_clean = transform_orders(df_raw)
    report = generate_business_report(df_clean)

    save_to_parquet(df_clean)
    save_report_to_json(report)
    print("--- [TEST] Carga finalizada exitosamente ---")