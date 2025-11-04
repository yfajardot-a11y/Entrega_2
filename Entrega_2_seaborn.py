import os
import sys
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df_sns= './blast_results/blast_results_4JUL_consensus_procesado.csv'
col_names = {
    0: 'Query_ID',
    1: 'Identidad',
    2: 'E_value',
    3: 'Cobertura',
    4: 'Score',
    5: 'Sequencia',
    6: 'NaN', #columna vacía
    7: 'Nombre_Virus',
    8: 'Genero',
    9: 'Familia',
    10: 'Pais',
    11: 'Huesped',
    12: 'Longitud'
}

df = pd.read_csv(df_sns, header=None, skiprows=[0])
df = df.rename(columns=col_names)

df = df.drop(columns=['NaN'], errors='ignore')

print("-------DataFrame cargado-------")
#print(df.head())

#GRÁFICO 1
print("\nGenerando Gráfico 1: Distribución del % de identidad...")
plt.figure(figsize=(7,4), facecolor='#B5DDA4')
sns.set_style("whitegrid")
sns.set_context("notebook")
ax= sns.histplot(df["Identidad"], bins=20, kde=True,color="#360A14",
                 edgecolor="#587D71", linewidth=1.2, alpha=0.8 )
ax.set_facecolor("#F9ECCC")
plt.title("Distribución del % de identidad", fontsize=16, fontweight='bold', fontfamily='serif')
plt.xlabel("% de Identidad", fontsize=12, fontstyle='italic', fontfamily='monospace')
plt.ylabel("Frecuencia", fontsize=12, fontfamily='sans-serif')
plt.tick_params(axis='both', labelsize=10, colors='#4DAA57')
plt.tight_layout()
plt.savefig('./graphics/01_Distribucion_Identidad.png', dpi=300)
print("Gráfico 1 guardado como '01_Distribucion_Identidad.png'")
plt.close()


#GRÁFICO 2
print("\nGenerando Gráfico 2: Gráfico de Violín (Score por País)...")
plt.figure(figsize=(12, 7))

top_paises = df['Pais'].value_counts().nlargest(10).index #filtro por los 10 más comunes
df_top_paises = df[df['Pais'].isin(top_paises)]

sns.violinplot(data=df_top_paises, x='Pais', y='Score',
               hue='Pais', palette='rocket', legend=False)
plt.title('Distribución del Score por País (Top 10 más frecuentes)')
plt.xlabel('País')
plt.ylabel('Score de BLAST')
plt.xticks(rotation=45, ha='right') #el eje quede rotado
plt.tight_layout() #para no sobreponer textos o elementos
plt.savefig('./graphics/02_Violin_Pais.png', dpi=300) #dpi 300 es aceptable
print("Gráfico 2 guardado como '02_Violin_Pais.png'")
plt.close() #liberar memoria y evitar superposición de gráficos


#GRÁFICO 3
print("\nGenerando Gráfico 3: Boxplot (Identidad por Huésped)...")
plt.figure(figsize=(12, 7))

top_huespedes = df['Huesped'].value_counts().nlargest(10).index #filtro por los 10 más comunes
df_top_huespedes = df[df['Huesped'].isin(top_huespedes)]

sns.boxplot(data=df_top_huespedes, x='Huesped', y='Identidad', hue='Huesped',palette='pastel', legend=False)
sns.stripplot(data=df_top_huespedes, x='Huesped', y='Identidad', color='black', alpha=0.4, jitter=0.2)
plt.title('Distribución de Identidad por Huésped (Top 10 más frecuentes)')
plt.xlabel('Huésped')
plt.ylabel('Porcentaje de Identidad (%)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('./graphics/03_Boxplot_Huesped.png', dpi=300)
print("Gráfico 3 guardado como '03_Boxplot_Huesped.png'")
plt.close()

#GRÁFICO 4
print("\nGenerando Gráfico 4: Gráfico de Burbuja...")
plt.figure(figsize=(12, 8))

sns.scatterplot(
    data=df,
    x='Cobertura',
    y='Identidad',
    size='Score',  #variable3:tamaño de la burbuja
    hue='Genero',  #variable4:color
    sizes=(30, 400), #rango de tamaños
    alpha=0.7
)
plt.title('Análisis de Hits: Identidad vs. Cobertura (Tamaño=Score, Color=Género)')
plt.xlabel('Cobertura de Query (%)')
plt.ylabel('Porcentaje de Identidad (%)')
plt.legend(bbox_to_anchor=(1.05, 1), loc=2, borderaxespad=0.)
plt.tight_layout()
plt.savefig('./graphics/04_Bubbleplot_Genero.png', dpi=300)
print("Gráfico 4 guardado como '04_Bubbleplot_Genero.png'")
plt.close()


#GRÁFICO 5
print("\nGenerando Gráfico 5: Mapa de Calor de Correlación...")
plt.figure(figsize=(10, 8))
columnas_metricas = ['Identidad', 'Cobertura', 'Score', 'E_value']

matriz_correlacion = df[columnas_metricas].corr() #calculo de la matriz de correlación
sns.heatmap(
    matriz_correlacion,
    annot=True,  #valor de correlación
    cmap='coolwarm',  #rojo (positivo) a azul (negativo)
    vmin=-1,  #minimo a -2
    vmax=1,  #máximo a 1
    fmt=".2f"  #2 decimales
)
plt.title('Mapa de Calor de Correlación entre Métricas de BLAST')
plt.tight_layout()
plt.savefig('./graphics/05_Heatmap_MétricasBLAST.png', dpi=300)
print("Gráfico 5 guardado como '05_Heatmap_MétricasBLAST.png'")
plt.close()


