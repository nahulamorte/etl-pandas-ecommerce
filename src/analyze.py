import pandas as pd

# 1. Función para números globales (devuelve un dict simple)
"""
  • Facturación total: La suma de todo lo vendido.
  • Ticket medio: Cuánto gasta en promedio un cliente por orden.
  • Total de órdenes: Cantidad de transacciones exitosas.
"""
def get_global_kpis(df: pd.DataFrame) -> dict:
    facturacion_total = df['total_amount'].sum()
    ticket_medio = df['total_amount'].mean()
    total_ordenes = len(df)

    kpis = {
        "facturacion_total": round(facturacion_total, 2),
        "ticket_medio": round(ticket_medio, 2),
        "total_ordenes": total_ordenes
    }
    return kpis


# 2. Función para categorías (devuelve un DataFrame agregado)
"""
    • Facturación por categoría: La suma de ventas por cada categoría de producto.
    • Cantidad unidades vendidas: La suma de cantidades por cada categoría de producto.
    • Ticket medio por categoria: El promedio de ventas por cada categoria de producto.
"""
def get_sales_by_category(df: pd.DataFrame) -> pd.DataFrame:
    df_category = (df.groupby('category')
    .agg(
        facturacion_total = ('total_amount', 'sum'),
        cantidad_unidades_vendidas = ('quantity', 'sum'),
        ticket_promedio = ('total_amount', 'mean')
    )
    .round(2)
    .sort_values(by='facturacion_total', ascending=False)
    .reset_index()
                   )
    return df_category

# 3. Función para países (devuelve un DataFrame con el top N)
def get_top_countries(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    df_top_countries = (df.groupby('customer_country').
    agg(
        facturacion_total = ('total_amount', 'sum'),
        cant_ordenes = ('order_id', 'count')
    )
    .round(2)
    .sort_values(by="facturacion_total", ascending=False)
    .head(n)
    .reset_index()
    )
    return df_top_countries


# 4. Función para evolución mensual (devuelve un DataFrame)
def get_monthly_trends(df: pd.DataFrame, n: int = 12) -> pd.DataFrame:
    df_monthly = (df.groupby('order_month').agg(
        facturacion_total = ('total_amount', 'sum'),
        facturacion_promedio = ('total_amount', 'mean'),
        cant_ordenes = ('order_id', 'count')
    )
    .round(2)
    .sort_values(by="facturacion_total", ascending=False)
    .head(n)
    .reset_index()
    )


    return df_monthly


# 5. La función principal que orquesta todo y devuelve el diccionario consolidado:
def generate_business_report(df: pd.DataFrame) -> dict:
    return {
        "global": get_global_kpis(df),
        "by_category": get_sales_by_category(df),
        "top_countries": get_top_countries(df),
        "by_month": get_monthly_trends(df)
    }
