import matplotlib.pyplot as plt
import numpy as np

Categoria = np.array(["Nueva York", "Los Ángeles", "San Francisco"])
Frecuencia = np.array([12327, 17129, 19923])

fig = plt.figure("Ejercicio 1")

plt.subplot(1, 2, 1)
plt.bar(Categoria, Frecuencia)

plt.subplot(1, 2, 2)
plt.barh(Categoria, Frecuencia)

fig.supxlabel("Ciudades")
fig.supylabel("Frecuencia")


plt.show()