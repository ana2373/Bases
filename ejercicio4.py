import psycopg2
import pandas as pd
import matplotlib.pyplot as plt

conexion = psycopg2.connect(
    host="localhost",
    database="ejemplo_db",
    user="ejemplo_user",
    password="0123",
    port="5432"
)

query = "SELECT * FROM productos;"
df = pd.read_sql(query, conexion)


print("=== DATOS ===")
print(df.head())

print("\n=== COLUMNAS ===")
print(df.columns)

print("\n=== INFO ===")
print(df.info())

print("\n=== DESCRIBE ===")
print(df.describe())


producto_mas_caro = df.loc[df['precio'].idxmax()]
print("\nProducto más costoso:")
print(producto_mas_caro)

producto_mayor_stock = df.loc[df['stock'].idxmax()]
print("\nProducto con mayor stock:")
print(producto_mayor_stock)

df['valor_total'] = df['precio'] * df['stock']
valor_total = df['valor_total'].sum()

print("\nValor total del inventario:")
print(valor_total)


df.sort_values(by='precio', ascending=False).head(10).plot(
    x='producto', y='precio', kind='bar', color='blue', legend=False
)
plt.title("Top 10 productos más costosos")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

df.sort_values(by='stock', ascending=False).head(10).plot(
    x='producto', y='stock', kind='bar', color='orange', legend=False
)
plt.title("Top 10 productos con mayor stock")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

df.sort_values(by='valor_total', ascending=False).head(10).plot(
    x='producto', y='valor_total', kind='bar', color='green', legend=False
)
plt.title("Top 10 productos por valor total")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
