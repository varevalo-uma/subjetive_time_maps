import sys
import math
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 1. Leer argumento
# =========================
if len(sys.argv) != 2:
    print("Uso: python analyze_experiment.py <archivo.csv>")
    sys.exit(1)

csv_path = sys.argv[1]

# =========================
# 2. Cargar datos
# =========================
# Saltamos las primeras 2 columnas (fecha+hora, número 2)
df = pd.read_csv(csv_path, usecols=[2, 3, 4, 5, 6, 7], names=[
    "Total Time",
    "Idle Time",
    "Num Commands",
    "Travelled Distance",
    "Min obs. Distance",
    "Success"
], header=None)

numeric_columns = [
    "Total Time",
    "Idle Time",
    "Num Commands",
    "Travelled Distance",
    "Min obs. Distance"
]

# =========================
# 3. Estadísticos resumen
# =========================
print("\n==============================")
print("ESTADÍSTICOS RESUMEN")
print("==============================")
print(df[numeric_columns + ["Success"]].describe())

# =========================
# 4. Boxplots individuales
# =========================
n = len(numeric_columns)
cols = 3
rows = math.ceil((n + 1) / cols)  # +1 para el gráfico de éxito/fracaso

plt.figure(figsize=(15, 8))

for i, col in enumerate(numeric_columns, 1):
    plt.subplot(rows, cols, i)
    success_data = df[df["Success"] == 1][col]
    plt.boxplot(success_data.dropna())
    plt.title(col)
    plt.ylabel(col)

# Agregar gráfico de éxito/fracaso
plt.subplot(rows, cols, n + 1)
success_count = (df["Success"] == 1).sum()
failure_count = (df["Success"] == -1).sum()
total = success_count + failure_count
success_pct = (success_count / total) * 100
failure_pct = (failure_count / total) * 100

plt.bar(["Success", "Failure"], [success_count, failure_count], color=["green", "red"])
plt.title("Tasa de Éxito/Fracaso")
plt.ylabel("Cantidad")
plt.text(0, success_count + 0.5, f"{success_count}\n({success_pct:.1f}%)", ha="center")
plt.text(1, failure_count + 0.5, f"{failure_count}\n({failure_pct:.1f}%)", ha="center")

plt.suptitle("Boxplots individuales", fontsize=14)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()

# =========================
# 5. Boxplots por éxito / fallo
# =========================
plt.figure(figsize=(15, 8))

for i, col in enumerate(numeric_columns, 1):
    plt.subplot(rows, cols, i)
    success_data = df[df["Success"] == 1][col]
    failure_data = df[df["Success"] == -1][col]

    plt.boxplot(
        [success_data, failure_data],
        labels=["Success", "Failure"]
    )
    plt.title(col)
    plt.ylabel(col)

plt.suptitle("Boxplots por resultado (Success vs Failure)", fontsize=14)
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()

