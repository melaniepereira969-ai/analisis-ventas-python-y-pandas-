import pandas as pd

df = pd.read_csv("ventas.csv")

df["total"] = df["cantidad"] * df["precio"]

print(df)
print("\nTotal de ventas:")
print(df["total"].sum())

#productos vendidos

ventas_por_producto = df.groupby("producto")["total"].sum()
print("\nVentas por producto:")
print(ventas_por_producto)

ventas_por_cliente = df.groupby("cliente")["total"].sum()
print("\nVentas por cliente:")
print(ventas_por_cliente)


