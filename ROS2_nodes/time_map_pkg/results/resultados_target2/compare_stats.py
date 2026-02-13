import sys
import math
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# =========================
# 1. Leer argumentos
# =========================
if len(sys.argv) != 3:
    print("Uso: python compare_stats.py <archivo1.csv> <archivo2.csv>")
    sys.exit(1)

csv_path1 = sys.argv[1]
csv_path2 = sys.argv[2]

# =========================
# 2. Cargar datos
# =========================
# Columnas del CSV: 0=fecha, 1-4=hora, 5=Total Time, 6=Idle Time, 7=Num Commands, 
#                   8=Travelled Distance, 9=Min obs. Distance, 10=Success, 11=Idle Time %
df1 = pd.read_csv(csv_path1, usecols=[5, 6, 7, 8, 9, 10, 11], names=[
    "Total Time",
    "Idle Time",
    "Num Commands",
    "Travelled Distance",
    "Min obs. Distance",
    "Success",
    "Idle Time %"
], header=None)

df2 = pd.read_csv(csv_path2, usecols=[5, 6, 7, 8, 9, 10, 11], names=[
    "Total Time",
    "Idle Time",
    "Num Commands",
    "Travelled Distance",
    "Min obs. Distance",
    "Success",
    "Idle Time %"
], header=None)

numeric_columns = [
    "Total Time",
    "Idle Time",
    "Num Commands",
    "Travelled Distance",
    "Min obs. Distance",
    "Idle Time %"
]

# =========================
# 3. Estadísticos comparativos
# =========================
print("\n==============================")
print("COMPARACIÓN DE ESTADÍSTICOS")
print("==============================")
print("\n--- Dataset 1 ---")
print(df1[numeric_columns + ["Success"]].describe())
print("\n--- Dataset 2 ---")
print(df2[numeric_columns + ["Success"]].describe())

# =========================
# 4. Comparación de tasas de éxito
# =========================
print("\n==============================")
print("COMPARACIÓN DE TASAS DE ÉXITO")
print("==============================")

success_count1 = (df1["Success"] == 1).sum()
failure_count1 = (df1["Success"] == -1).sum()
total1 = success_count1 + failure_count1
success_pct1 = (success_count1 / total1) * 100 if total1 > 0 else 0

success_count2 = (df2["Success"] == 1).sum()
failure_count2 = (df2["Success"] == -1).sum()
total2 = success_count2 + failure_count2
success_pct2 = (success_count2 / total2) * 100 if total2 > 0 else 0

print(f"\nDataset 1: {success_count1}/{total1} éxitos ({success_pct1:.1f}%)")
print(f"Dataset 2: {success_count2}/{total2} éxitos ({success_pct2:.1f}%)")
print(f"Diferencia: {success_pct2 - success_pct1:.1f}%")

# =========================
# 5. Boxplots comparativos
# =========================
n = len(numeric_columns)
cols = 3
rows = math.ceil((n + 1) / cols)

plt.figure(figsize=(15, 4 * rows))

for i, col in enumerate(numeric_columns, 1):
    plt.subplot(rows, cols, i)
    data1 = df1[df1["Success"] == 1][col].dropna()
    data2 = df2[df2["Success"] == 1][col].dropna()
    
    plt.boxplot([data1, data2], labels=["Dataset 1", "Dataset 2"])
    plt.title(col)
    plt.ylabel(col)
    plt.grid(axis='y', alpha=0.3)

# Gráfico de tasas de éxito/fracaso
plt.subplot(rows, cols, n + 1)
x = np.arange(2)
width = 0.35

plt.bar(x - width/2, [success_count1, failure_count1], width, label='Dataset 1', color=['green', 'red'])
plt.bar(x + width/2, [success_count2, failure_count2], width, label='Dataset 2', color=['lightgreen', 'lightcoral'])

plt.ylabel('Cantidad')
plt.title('Tasa de Éxito/Fracaso')
plt.xticks(x, ['Success', 'Failure'])
plt.legend()

# Añadir porcentajes
plt.text(-width/2, success_count1 + 0.5, f"{success_pct1:.1f}%", ha='center', fontsize=9)
plt.text(width/2, success_count2 + 0.5, f"{success_pct2:.1f}%", ha='center', fontsize=9)

plt.suptitle("Comparación de Datasets (solo casos exitosos)", fontsize=14)
plt.tight_layout(rect=[0, 0, 1, 0.97], h_pad=3, w_pad=2)
plt.show()

# =========================
# 6. Boxplots comparativos por resultado
# =========================
plt.figure(figsize=(15, 4 * rows))

for i, col in enumerate(numeric_columns, 1):
    plt.subplot(rows, cols, i)
    
    success_data1 = df1[df1["Success"] == 1][col].dropna()
    failure_data1 = df1[df1["Success"] == -1][col].dropna()
    success_data2 = df2[df2["Success"] == 1][col].dropna()
    failure_data2 = df2[df2["Success"] == -1][col].dropna()
    
    positions = [1, 2, 4, 5]
    plt.boxplot(
        [success_data1, failure_data1, success_data2, failure_data2],
        positions=positions,
        widths=0.6
    )
    
    plt.xticks([1.5, 4.5], ['Dataset 1', 'Dataset 2'])
    plt.title(col)
    plt.ylabel(col)
    
    # Añadir línea divisoria
    plt.axvline(x=3, color='gray', linestyle='--', linewidth=0.5)
    
    # Añadir leyenda solo en el primer subplot
    if i == 1:
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor='lightblue', label='Success'),
            Patch(facecolor='lightcoral', label='Failure')
        ]
        plt.legend(handles=legend_elements, loc='upper right')

plt.suptitle("Comparación por resultado (Success vs Failure)", fontsize=14)
plt.tight_layout(rect=[0, 0, 1, 0.97], h_pad=3, w_pad=2)
plt.show()

# =========================
# 7. Comparación de medias
# =========================
print("\n==============================")
print("COMPARACIÓN DE MEDIAS (solo casos exitosos)")
print("==============================")
print(f"\n{'Parámetro':<25} {'Dataset 1':<15} {'Dataset 2':<15} {'Diferencia':<15} {'Cambio %'}")
print("-" * 85)

for col in numeric_columns:
    mean1 = df1[df1["Success"] == 1][col].mean()
    mean2 = df2[df2["Success"] == 1][col].mean()
    diff = mean2 - mean1
    pct_change = (diff / mean1 * 100) if mean1 != 0 else 0
    
    print(f"{col:<25} {mean1:<15.2f} {mean2:<15.2f} {diff:<15.2f} {pct_change:>6.1f}%")
