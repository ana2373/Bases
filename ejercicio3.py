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
query = "SELECT * FROM empleados"
df = pd.read_sql(query, conexion)
df.groupby('departamento').size().sort_values(ascending=False)
df.loc[df['salario'].idxmax()]
df['antiguedad'].mean()
df.groupby('departamento')['salario'].mean().plot(kind='bar')

plt.title('departamento mayor salario')
plt.xlabel('departamento')
plt.ylabel('salario promedio')
plt.xticks(rotation=35)
plt.show()