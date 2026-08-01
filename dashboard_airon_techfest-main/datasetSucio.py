import pandas as pd
import numpy as np

# Configuración para que los resultados sean siempre iguales al probar
np.random.seed(42)

# 1. Definimos la base de datos
n_filas = 100
provincias = ['Pichincha', 'Guayas', 'Azuay', 'Manabí', 'Chimborazo', 'Tungurahua']

data = {
    'Provincia': np.random.choice(provincias, n_filas),
    'Presupuesto_USD': np.random.uniform(1000, 5000, n_filas),
    'Impacto_Social': np.random.randint(1, 100, n_filas),
    'Edad_Promedio': np.random.randint(18, 65, n_filas)
}

df_sucio = pd.DataFrame(data)

# --- ENSUCIANDO LOS DATOS ---

# 2. Agregar valores NULOS (NaN) 
# Ponemos nulos en el 10% de las filas de presupuesto e impacto
df_sucio.loc[np.random.choice(df_sucio.index, 10), 'Presupuesto_USD'] = np.nan
df_sucio.loc[np.random.choice(df_sucio.index, 10), 'Impacto_Social'] = np.nan
df_sucio.loc[np.random.choice(df_sucio.index, 5), 'Provincia'] = np.nan

# 3. Agregar DUPLICADOS
# Repetimos las primeras 5 filas al final
df_sucio = pd.concat([df_sucio, df_sucio.head(5)], ignore_index=True)

# 4. Agregar OUTLIERS (Valores Atípicos) 
# Valores extremadamente altos que rompen las gráficas
df_sucio.loc[0, 'Presupuesto_USD'] = 999999  # Un presupuesto imposible
df_sucio.loc[1, 'Edad_Promedio'] = 250       # Alguien de 250 años

# 5. Guardar el archivo
df_sucio.to_csv('datos_sucios_techfest.csv', index=False)
print("✅ Archivo 'datos_sucios_techfest.csv' generado con éxito.")