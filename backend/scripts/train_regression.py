"""
Entrena un modelo de regresion que predice el Presupuesto_USD
a partir de Provincia, Impacto_Social y Edad_Promedio.
"""
import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "..", "dashboard_airon_techfest-main", "datos_hackathon_test.csv")
MODELS_DIR = os.path.join(BASE_DIR, "models")

CATEGORICAL_FEATURES = ["Provincia"]
NUMERIC_FEATURES = ["Impacto_Social", "Edad_Promedio"]
FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES
TARGET = "Presupuesto_USD"


def main():
    df = pd.read_csv(CSV_PATH)
    df = df.dropna(subset=FEATURES + [TARGET])

    provincias = sorted(df["Provincia"].unique().tolist())
    X = pd.get_dummies(df[FEATURES], columns=CATEGORICAL_FEATURES)
    dummy_columns = X.columns.tolist()
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print(f"MAE: {mean_absolute_error(y_test, y_pred):.2f}")
    print(f"R2: {r2_score(y_test, y_pred):.3f}")

    os.makedirs(MODELS_DIR, exist_ok=True)
    output_path = os.path.join(MODELS_DIR, "regression_model.pkl")
    joblib.dump(
        {
            "model": model,
            "categorical_features": CATEGORICAL_FEATURES,
            "numeric_features": NUMERIC_FEATURES,
            "dummy_columns": dummy_columns,
            "provincias": provincias,
            "target": TARGET,
        },
        output_path,
    )
    print(f"Modelo guardado en {output_path}")


if __name__ == "__main__":
    main()
