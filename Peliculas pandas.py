import pandas as pd

df = pd.read_csv('input/peliculas.csv')
df2 = df[["titulo", "genero","calificacion"]]

df2["clasica"] = df["anio"] < 1995


df2["apreciacion"] = pd.cut(df2["calificacion"], bins=[0, 3, 5, 7, 8.5, 10], labels=["Pesima", "Mala", "Regular", "Buena", "Excelente"])

df2.to_csv(
"output/Transformacion_datos.csv",
index=False
)

promedio_genero = df.groupby("genero")["calificacion"].mean()
cantidad_genero = df.groupby("genero").size()

df_analisis = pd.DataFrame({
    "promedio_genero": promedio_genero,
    "cantidad_genero": cantidad_genero
}).reset_index()
df_analisis.to_excel(
"output/analisis.xlsx",
index=True
)
print(df_analisis)