"""
Entrena un modelo de clasificación que predice la Provincia
a partir de Presupuesto_USD, Impacto_Social y Edad_Promedio.
"""
import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "..", "dashboard_airon_techfest-main", "datos_hackathon_test.csv")
MODELS_DIR = os.path.join(BASE_DIR, "models")

FEATURES = ["Presupuesto_USD", "Impacto_Social", "Edad_Promedio"]
TARGET = "Provincia"


def main():
    df = pd.read_csv(CSV_PATH)
    df = df.dropna(subset=FEATURES + [TARGET])

    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
    print(classification_report(y_test, y_pred, zero_division=0))

    os.makedirs(MODELS_DIR, exist_ok=True)
    output_path = os.path.join(MODELS_DIR, "classification_model.pkl")
    joblib.dump({"model": model, "features": FEATURES, "target": TARGET}, output_path)
    print(f"Modelo guardado en {output_path}")


if __name__ == "__main__":
    main()
