from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DATA_PATH = BASE_DIR / "data" / "raw" / "orders_raw.csv"
def extract_order(filepath: str | Path = DEFAULT_DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(filepath)

    print("Extracción de datos completada. Primeras filas del DataFrame:")
    print(df.shape)

    print("")

    print("Las primeras 5 filas del DataFrame son: ")
    print(df.head())

    print("")

    print("Las ultimas 5 filas del DataFrame son: ")
    print(df.tail())

    print("")

    print("Los distintos tipos de datos de cada columna son:  ")
    print(df.dtypes)

    print("")

    print("Estadisticas del DataFrame: ")
    print(df.describe())

    print("")

    print("La cantidad de nulos es: ")
    print(df.isnull().sum())

    return df



if __name__ == "__main__":
    df_raw = extract_order()



