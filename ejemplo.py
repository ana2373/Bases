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

query = "SELECT * FROM ventas"
df = pd.read_sql(query, conexion)

df["ingreso"] = df["cantidad"] * df["precio_unitario"]

ingresos_producto = df.groupby("producto")["ingreso"].sum()
ventas_ciudad = df.groupby("ciudad")["ingreso"].sum()

mas_vendido = df.groupby("producto")["cantidad"].sum().idxmax()

print(ingresos_producto)
print("Más vendido:", mas_vendido)
print(ventas_ciudad)

ingresos_producto.plot(kind="bar")
plt.show()

ventas_ciudad.plot(kind="bar")
plt.show()
