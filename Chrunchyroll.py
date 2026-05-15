import pandas as pd

# Ruta del archivo
ruta_archivo = r'C:\Users\contr\OneDrive\Documentos\Crunchyroll_Anime_Ratings_and_Reviews_Dataset.csv'

# Leer el archivo CSV correctamente
df = pd.read_csv(ruta_archivo, sep=',', quotechar='"')

# Ver las primeras filas para confirmar que está bien
print(df.head())

# Guardar como Excel limpio
ruta_excel = r'C:\Users\contr\OneDrive\Documentos\Crunchyroll_Limpio.xlsx'
df.to_excel(ruta_excel, index=False)

print(f"✅ Archivo guardado perfectamente en: {ruta_excel}")