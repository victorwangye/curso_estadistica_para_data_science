import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame([
    {"Ciudad": "San Francisco", "Ventas": 19923},    
    {"Ciudad": "Los Ángeles", "Ventas": 17129},    
    {"Ciudad": "Nueva York", "Ventas": 12327}    
])

df["Frecuencia Relativa"] = df["Ventas"] / df["Ventas"].sum()
df["Frecuencia Acumulada"] = df["Frecuencia Relativa"].cumsum()


fig, ax1 = plt.subplots(num="Ejercicio 3")
x = df["Ciudad"]
y = df["Ventas"]
plt.ylabel("Ventas")

ax1.bar(x, y, zorder=2)
ax1.grid(axis="y", zorder=0)

ax2 = ax1.twinx()
ax2.plot(df["Ciudad"], df["Frecuencia Acumulada"], marker= "o", zorder=3, color="orange")
ax2.set_ylim(0, 1.1)

plt.show()