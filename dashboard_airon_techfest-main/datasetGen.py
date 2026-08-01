import pandas as pd
import numpy as np

# Creamos datos ficticios de ejemplo ecuatoriano
provincias = ['Pichincha', 'Guayas', 'Azuay', 'Manabí', 'Chimborazo', 'Loja', 'Tungurahua']
data = {
    'Provincia': np.random.choice(provincias, 100),
    'Presupuesto_USD': np.random.randint(1000, 5000, 100),
    'Impacto_Social': np.random.uniform(1, 10, 100),
    'Edad_Promedio': np.random.randint(18, 65, 100)
}

df_test = pd.DataFrame(data)
df_test.to_csv('datos_hackathon_test.csv', index=False)
print("¡CSV creado con éxito!")