import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Parámetros
sample_rate = 125  # Hz

# Nombre Tarea
nombre = "F3"
# nombre = "F7"
# nombre = "Fp1"
# nombre = "Fz"
# nombre = "T3"

nombre_persona = "Jimmy Bakir"  # "Tiara Rojas"  # "Jimmy Bakir"
folder = "jimmy"  # "tiara"  # "jimmy"

# Leer archivo
df = pd.read_csv(
    f"{folder}/{nombre} - {nombre_persona}.recording.txt",
    sep="\s+",  # separador espacio en blanco, + (uno o mass)
    header=None,  # no tiene cabecera (nombres de columnas)
    names=[
        "Canal 1",
        "Canal 2",
        "Canal 3",
        "Canal 4",
    ],  # nombres que ponemos como header
)

# Crear vector de tiempo en segundos
tiempo = np.arange(len(df)) / sample_rate
# np.arange crea un vector desde 0 hasta len(df), al dividir entre sample rate se divide cada valor del vector
# entre la frecuencia de muestreo para obtener el tiempo en segundos

# Colores y offsets
colors = [
    "#1f77b4",
    "#ff7f0e",
    "#2ca02c",
    "#d62728",
]  # colores para los canales en hexadecimal
offsets = [
    -100,
    0,
    100,
    200,
]  # desplazamientos verticales en la grafica para no sobreponer las señales de cada canal

# ============================================================
# 1) Todos los canales superpuestos
plt.figure(figsize=(12, 6))  # se define el tamaño de la figura (ancho, alto)
for i, col in enumerate(df.columns):
    # enumerate crea una lista de par <indice,valor> donde valor es el dato de la columna,
    # i lo usa para saber que color usar, cada columna es un canal por lo que corresponde a un color
    # recorre cada columna (canal) para graficar su correspondiente señal
    plt.plot(
        tiempo, df[col], label=col, color=colors[i], linewidth=2
    )  # plot sirve para graficar con matplotlib, grafica de líneas
    # recibe como parametros los datos del eje x, datos de eje y
    # el tiempo es el mismo para las 4 columnas, label es la etiqueta para ese canal
    # linewidth el grosor de la linea

plt.title("Señales de 4 Canales (Superpuestos)", fontsize=16, weight="bold")
plt.xlabel("Tiempo (s)", fontsize=12)
plt.ylabel("Amplitud", fontsize=12)
plt.legend(title="Canales")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig(f"graficas_mapeo/{nombre_persona}/{nombre}_canales_superpuestos.png")
# plt.show()

# ============================================================
# 2) Subplots (uno arriba del otro)
fig, axs = plt.subplots(4, 1, figsize=(12, 10), sharex=True)
# axs es la rejilla de subgraficas (array de 4 axes o subgraficas)
# 4 filas, 1 columna
# sharex para compartir el mismo eje x

for i, col in enumerate(df.columns):
    axs[i].plot(tiempo, df[col], color=colors[i], linewidth=2)
    axs[i].set_ylabel(col, fontsize=10)
    axs[i].grid(True, linestyle="--", alpha=0.6)

axs[-1].set_xlabel(
    "Tiempo (s)", fontsize=12
)  # -1 es el último elemento, para poner el label en el ultimo subgrafico
fig.suptitle("Señales de 4 Canales (Separados)", fontsize=16, weight="bold")
plt.tight_layout(rect=[0, 0, 1, 0.97])
plt.savefig(
    f"graficas_mapeo/{nombre_persona}/{nombre}_canales_separados.png"
)  # guardar la figura como imagen png
# plt.show() #mostrar la figura desde python

# ============================================================
# 3) Superpuestos con desplazamiento (offsets)
plt.figure(figsize=(12, 6))
for i, col in enumerate(df.columns):
    plt.plot(
        tiempo,
        df[col]
        + offsets[
            i
        ],  # el offset desplaza las señales para que cada no s e superpongan los canales
        label=f"{col} (offset {offsets[i]})",
        color=colors[i],
        linewidth=2,
    )

plt.title(
    "Señales de 4 Canales con Desplazamiento Vertical", fontsize=16, weight="bold"
)
plt.xlabel("Tiempo (s)", fontsize=12)
plt.ylabel("Amplitud + Offset", fontsize=12)
plt.legend(title="Canales")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig(
    f"graficas_mapeo/{nombre_persona}/{nombre}_canales_desplazamiento_vertical.png"
)
# plt.show()
