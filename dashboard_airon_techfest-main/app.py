import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(page_title="Data Insights - AIRON 2026", layout="wide")
st.title("📊 Dashboard de Exploración y Análisis de Datos")

# 1. Carga Dinámica del Dataset (Eje 2) [cite: 23]
uploaded_file = st.sidebar.file_uploader("Cargar archivo CSV o Excel", type=["csv", "xlsx"])


if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("Dataset cargado correctamente.")

    if 'df_limpio' in st.session_state:
        df = st.session_state['df_limpio']

    st.sidebar.header("🛠️ Preprocesamiento")

    # Tercero: Ahora el botón puede usar 'df' porque ya existe arriba
    if st.sidebar.button("✨ Ejecutar Limpieza Automática"):
        antes = len(df)
        df = df.drop_duplicates()
        
        # Imputación de nulos para automatizar el pipeline 
        cols_num = df.select_dtypes(include=['number']).columns
        cols_cat = df.select_dtypes(include=['object']).columns
        
        df[cols_num] = df[cols_num].fillna(df[cols_num].mean())
        df[cols_cat] = df[cols_cat].fillna("No registrado")
        
        # NUEVO: Eliminación de Atípicos (Outliers) 
        cols_num = df.select_dtypes(include=['number']).columns
        for col in cols_num:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            limite_inferior = Q1 - 1.5 * IQR
            limite_superior = Q3 + 1.5 * IQR
            
            # Filtramos el dataframe para mantener solo lo que está en el rango
            df = df[(df[col] >= limite_inferior) & (df[col] <= limite_superior)]
        
        st.sidebar.success("¡Limpieza completada!")
        st.session_state['df_limpio'] = df
        st.rerun() # Forzamos recarga para que los gráficos usen los datos nuevos

    # Pestañas para organizar la narrativa 
    tab1, tab2, tab3 = st.tabs(["Análisis Univariado", "Relaciones Bivariadas", "Geo-Estadística"])

    with tab1:
        st.header("🔍 Exploración de Variables")
        # Selección de variable para análisis descriptivo [cite: 23, 24]
        var_univariada = st.selectbox("Selecciona una variable:", df.columns)
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Estadísticos Descriptivos:**")
            st.dataframe(df[var_univariada].describe())
        
        with col2:
            fig = px.histogram(df, x=var_univariada, marginal="box", title=f"Distribución de {var_univariada}")
            st.plotly_chart(fig)

    with tab2:
        st.header("🔗 Comportamiento Bivariado Dinámico")

        columnas_numericas = df.select_dtypes(include=['number']).columns.tolist()

        if len(columnas_numericas) >= 2:
            col_a, col_b = st.columns(2)
            with col_a:
                var_x = st.selectbox("Variable X (Independiente):", columnas_numericas, index=0)
            with col_b:
                var_y = st.selectbox("Variable Y (Dependiente):", columnas_numericas, index=1)

            # --- VALIDACIÓN DE VARIABLES ---
            if var_x == var_y:
                st.warning(f"⚠️ **Atención:** Has seleccionado '{var_x}' en ambos ejes. Selecciona una variable distinta para analizar la correlación.")
                st.info("💡 Tip de Insight: Comparar una variable contra sí misma siempre dará una correlación perfecta (1.0), lo cual no aporta valor al análisis.")
            else:
                # Solo corre el gráfico si las variables son diferentes
                fig_scatter = px.scatter(df, x=var_x, y=var_y, trendline="ols",
                                        title=f"Relación: {var_x} vs {var_y}")
                st.plotly_chart(fig_scatter, use_container_width=True)

                st.write("**Correlación de Pearson:**")
                st.write(df[[var_x, var_y]].corr())
        else:
            st.error("El dataset no tiene suficientes columnas numéricas para este eje.")

    with tab3:
            st.header("🗺️ Análisis Geo-estadístico del Ecuador")
            st.info("Este módulo asocia los resultados al entorno ecuatoriano, tal como sugiere la guía técnica.")

            # 1. Diccionario de coordenadas básicas (Provincias del Ecuador)
            coords_ecuador = {
                'Pichincha': [-0.2295, -78.5243],
                'Guayas': [-2.1894, -79.8891],
                'Azuay': [-2.9001, -79.0059],
                'Manabí': [-1.0545, -80.4544],
                'Chimborazo': [-1.6731, -78.6483],
                'Loja': [-3.9931, -79.2042],
                'Tungurahua': [-1.2417, -78.6197]
            }

            # 2. Preparamos los datos para el mapa
            # Creamos columnas de Latitud y Longitud basadas en la columna 'Provincia'
            df['lat'] = df['Provincia'].map(lambda x: coords_ecuador.get(x, [0, 0])[0])
            df['lon'] = df['Provincia'].map(lambda x: coords_ecuador.get(x, [0, 0])[1])

            # Filtramos filas que no tengan coordenadas (por si hay provincias nuevas)
            df_mapa = df[df['lat'] != 0]

            # 3. Selección de métrica para visualizar
            metrica_mapa = st.selectbox("Selecciona la métrica para el mapa:", columnas_numericas)

            # 4. Creación del Mapa con Plotly
            fig_map = px.scatter_geo(
                df_mapa,
                lat='lat',
                lon='lon',
                size=metrica_mapa,
                color=metrica_mapa,
                hover_name='Provincia',
                scope='south america',
                title=f"Distribución Geográfica de {metrica_mapa}",
                template="plotly_dark"
            )

            # Centramos el mapa en Ecuador
            fig_map.update_geos(
                lataxis_range=[-5, 2],
                lonaxis_range=[-81, -75],
                visible=False, resolution=50,
                showcountries=True, countrycolor="RebeccaPurple"
            )

            st.plotly_chart(fig_map, use_container_width=True)

else:
    # Mensaje de bienvenida para que la pantalla no sea 'negra' o vacía
    st.info("👋 ¡Bienvenido! Por favor, carga un archivo en el menú lateral para comenzar el análisis.")
    st.image("https://via.placeholder.com/800x400?text=Esperando+Dataset+para+generar+Insights", use_container_width=True)