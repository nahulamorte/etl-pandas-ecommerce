import pandas as pd

def transform_orders(df_raw: pd.DataFrame) -> pd.DataFrame:
    df_clean = df_raw.copy()

    #Eliminar registros duplicados
    duplicados_totales = df_clean.duplicated().sum()
    duplicados_id = df_clean.duplicated(subset=['order_id']).sum()

    if duplicados_totales > 0 or duplicados_id:
        df_clean = df_clean.drop_duplicates(subset=['order_id'], keep='first')

    # Verificar que las fechas estén en formato datetime
    df_clean['order_date'] = pd.to_datetime(df_clean['order_date'], format='mixed')

    #Tengo que limpiar esos 22 registros que tienen un valor de null, tambien tengo que verificar que no haya duplicados.
    df_clean['customer_country'] = df_clean['customer_country'].str.strip().str.title()
    df_clean['customer_country'] = df_clean['customer_country'].replace("", None).fillna('Desconocido')



    # Verificar y normalizar los datos de 'product_name'
    df_clean['product_name'] = df_clean['product_name'].str.strip().str.title()
    df_clean['product_name'] = df_clean['product_name'].replace("", None).fillna('Desconocido')

    #Verificar y normalizar los datos de 'category'
    df_clean['category'] = df_clean['category'].str.strip().str.title()
    df_clean['category'] = df_clean['category'].replace("", None).fillna('Desconocido')

    #Verificar y normalizar los datos de 'unit_price'
    df_clean['unit_price'] = pd.to_numeric(df_clean['unit_price'], errors='coerce')
    df_clean = df_clean[df_clean['unit_price'] > 0]

    #Verificar y normalizar los datos de 'quantity'
    df_clean['quantity'] = pd.to_numeric(df_clean['quantity'], errors='coerce')
    df_clean = df_clean[df_clean['quantity'] > 0]

    #Verificar y normalizar los datos de 'payment_method'
    df_clean['payment_method'] = df_clean['payment_method'].str.strip().str.title()
    df_clean['payment_method'] = df_clean['payment_method'].replace("", None).fillna('Sin registrar')

    #Verificar y normalizar los datos de 'discount_percent'
    df_clean['discount_percent'] = pd.to_numeric(df_clean['discount_percent'], errors='coerce')
    df_clean = df_clean[(df_clean['discount_percent'] >= 0) & (df_clean['discount_percent'] <= 1)]

    # Cálculos Financieros Vectorizados
    subtotal = df_clean['unit_price'] * df_clean['quantity']
    discount_amount = subtotal * df_clean['discount_percent']
    df_clean['total_amount'] = (subtotal - discount_amount).round(2)

    # Enriquecimiento Temporal (para analizar por mes y día después)
    df_clean['order_month'] = df_clean['order_date'].dt.to_period('M').astype(str)
    df_clean['day_name'] = df_clean['order_date'].dt.day_name()

    return df_clean

if __name__ == "__main__":
    from src.extract import extract_order

    df_raw = extract_order()
    df_clean = transform_orders(df_raw)
    print("")
    print("Filas limpias resultantes:", df_clean.shape)
    print(df_clean.head())





"""
order_id                str done
order_date              str done
customer_id             str done
customer_country        str done
product_name            str done 
category                str done
unit_price          float64 done
quantity            float64 done
payment_method          str done
discount_percent    float64 done
dtype: object
"""
