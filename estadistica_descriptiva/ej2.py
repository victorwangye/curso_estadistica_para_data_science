import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame([
    {"Ciudad": "Nueva York", "Ventas": 12327},
    {"Ciudad": "Los Ángeles", "Ventas": 17129},
    {"Ciudad": "San Francisco", "Ventas": 19923}
])

"""
# manual
total = 0

for v in df["Ventas"]:
    total = total + v

frecuencia_relativa = []

for  v in df["Ventas"]:
    fr = v / total
    frecuencia_relativa.append(fr)

df["Frecuencia Relativa"] = frecuencia_relativa
    
print(df)
"""

df["Frecuencia"] = df["Ventas"] / df["Ventas"].sum()
df["Porcentaje"] = df["Frecuencia"] * 100

plt.figure("Ejercicio 2")

plt.pie(df["Porcentaje"], labels=df["Ciudad"], autopct="%1.0f%%")
plt.show()