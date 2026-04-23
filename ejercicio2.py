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
query = "SELECT * FROM clientes" 

df = pd.read_sql(query, conexion)

df.groupby('ciudad').size().sort_values(ascending=False)

df['compras'].mean()
df.loc[df['compras'].idxmax()]
df['ciudad'].value_counts().plot(kind='bar')
plt.title('Número de clientes por ciudad')
plt.show()