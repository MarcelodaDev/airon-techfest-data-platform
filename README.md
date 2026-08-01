# AIRON Techfest — Dashboard & API de Predicciones

Proyecto de análisis y machine learning sobre datos ficticios de proyectos de
impacto social en Ecuador. Combina tres piezas independientes:

1. Un **dashboard interactivo (Streamlit)** para explorar y limpiar el dataset.
2. Una **API (FastAPI)** que sirve dos modelos de scikit-learn: clasificación
   y regresión.
3. Un **frontend web (HTML/CSS/JS + Chart.js)** que consume la API con un
   formulario y visualiza las predicciones.

## Índice

- [Estructura del proyecto](#estructura-del-proyecto)
- [Dataset](#dataset)
- [Tecnologías](#tecnologías)
- [Cómo correr el dashboard](#cómo-correr-el-dashboard-streamlit)
- [Cómo correr el backend](#cómo-correr-el-backend-fastapi)
- [Cómo correr el frontend](#cómo-correr-el-frontend)
- [Capturas de pantalla](#capturas-de-pantalla)

## Estructura del proyecto

```
HackatonDataSet-main/
├── dashboard_airon_techfest-main/   # Dashboard Streamlit de exploración de datos
│   ├── app.py
│   ├── datasetGen.py                # Genera datos_hackathon_test.csv (datos limpios)
│   ├── datasetSucio.py              # Genera datos_sucios_techfest.csv (datos con errores)
│   └── datos_hackathon_test.csv     # Dataset usado para entrenar los modelos
├── backend/
│   ├── app/
│   │   ├── main.py                  # App FastAPI + CORS
│   │   ├── routes/predict.py        # Endpoints /predict/clasificacion y /predict/regresion
│   │   └── services/predict_service.py  # Carga de modelos .pkl y lógica de predicción
│   ├── scripts/
│   │   ├── train_classification.py  # Entrena el modelo de clasificación
│   │   └── train_regression.py      # Entrena el modelo de regresión
│   ├── models/                      # Modelos entrenados (.pkl)
│   └── requirements.txt
└── frontend/
    ├── index.html
    ├── css/styles.css
    └── js/
        ├── main.js                  # Llamadas a la API y manejo de formularios
        └── charts.js                # Gráficos con Chart.js
```

## Dataset

`dashboard_airon_techfest-main/datos_hackathon_test.csv` contiene 100 registros
sintéticos con estas columnas:

| Columna           | Tipo    | Descripción                                  |
|-------------------|---------|-----------------------------------------------|
| `Provincia`       | texto   | Provincia del proyecto (7 provincias de Ecuador) |
| `Presupuesto_USD` | numérico | Presupuesto asignado al proyecto             |
| `Impacto_Social`  | numérico | Índice de impacto social (0-10)              |
| `Edad_Promedio`   | numérico | Edad promedio de los beneficiarios           |

Los datos son generados aleatoriamente (ver `datasetGen.py`), por lo que no
existe una relación real entre las variables: el objetivo del proyecto es
demostrar el pipeline completo (entrenamiento → API → consumo desde un
frontend), no maximizar métricas de precisión.

A partir de estas columnas se entrenan dos modelos:

- **Clasificación**: predice `Provincia` a partir de `Presupuesto_USD`,
  `Impacto_Social` y `Edad_Promedio`.
- **Regresión**: predice `Presupuesto_USD` a partir de `Provincia`,
  `Impacto_Social` y `Edad_Promedio`.

## Tecnologías

- **Dashboard**: Python, Streamlit, Plotly, Pandas
- **Backend**: Python, FastAPI, Uvicorn, scikit-learn, Pandas, Joblib
- **Frontend**: HTML5, CSS3, JavaScript (vanilla), Chart.js
- **Modelos**: RandomForestClassifier / RandomForestRegressor (scikit-learn)

## Cómo correr el dashboard (Streamlit)

```bash
cd dashboard_airon_techfest-main
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
streamlit run app.py
```

Se abrirá en `http://localhost:8501`. Sube el archivo `datos_hackathon_test.csv`
(o `datos_sucios_techfest.csv` para probar el flujo de limpieza) desde la
barra lateral.

## Cómo correr el backend (FastAPI)

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt

# Entrenar los modelos (genera los .pkl en backend/models/)
python scripts/train_classification.py
python scripts/train_regression.py

# Levantar la API
uvicorn app.main:app --reload --port 8000
```

La API queda disponible en `http://127.0.0.1:8000` (documentación
interactiva en `http://127.0.0.1:8000/docs`).

### Endpoints principales

| Método | Ruta                        | Descripción                                   |
|--------|-----------------------------|------------------------------------------------|
| GET    | `/health`                   | Estado de la API                               |
| GET    | `/predict/provincias`       | Lista de provincias válidas                    |
| POST   | `/predict/clasificacion`    | Recibe features numéricas, devuelve la provincia predicha y sus probabilidades |
| POST   | `/predict/regresion`        | Recibe provincia + features, devuelve el presupuesto estimado |

Ejemplo de request para `/predict/clasificacion`:

```json
{
  "presupuesto_usd": 3200,
  "impacto_social": 6.5,
  "edad_promedio": 35
}
```

Ejemplo de request para `/predict/regresion`:

```json
{
  "provincia": "Pichincha",
  "impacto_social": 6.5,
  "edad_promedio": 35
}
```

## Cómo correr el frontend

El frontend es estático y consume la API por `fetch`, por lo que necesita
servirse por HTTP (no abrir el `.html` directamente con doble clic, para
evitar restricciones del navegador con `file://`):

```bash
cd frontend
python -m http.server 5500
```

Luego abre `http://127.0.0.1:5500` en el navegador, con el backend corriendo
en paralelo en `http://127.0.0.1:8000`.

Si necesitas apuntar a otra URL de API, cambia la constante `API_BASE_URL` en
`frontend/js/main.js`.

## Capturas de pantalla

> Reemplaza estas imágenes con capturas reales del proyecto corriendo.

![Dashboard Streamlit](docs/screenshots/dashboard.png)
![Frontend - Clasificación y Regresión](docs/screenshots/frontend.png)
![Documentación interactiva de la API (Swagger)](docs/screenshots/api-docs.png)
