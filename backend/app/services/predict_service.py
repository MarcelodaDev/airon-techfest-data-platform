"""Carga los modelos entrenados y ejecuta las predicciones."""
import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS_DIR = os.path.join(BASE_DIR, "models")

CLASSIFICATION_MODEL_PATH = os.path.join(MODELS_DIR, "classification_model.pkl")
REGRESSION_MODEL_PATH = os.path.join(MODELS_DIR, "regression_model.pkl")


class ModelNotFoundError(Exception):
    pass


class PredictService:
    def __init__(self):
        self._classification_bundle = None
        self._regression_bundle = None

    def _load_classification_bundle(self):
        if self._classification_bundle is None:
            if not os.path.exists(CLASSIFICATION_MODEL_PATH):
                raise ModelNotFoundError(
                    "El modelo de clasificacion no existe. Ejecuta backend/scripts/train_classification.py"
                )
            self._classification_bundle = joblib.load(CLASSIFICATION_MODEL_PATH)
        return self._classification_bundle

    def _load_regression_bundle(self):
        if self._regression_bundle is None:
            if not os.path.exists(REGRESSION_MODEL_PATH):
                raise ModelNotFoundError(
                    "El modelo de regresion no existe. Ejecuta backend/scripts/train_regression.py"
                )
            self._regression_bundle = joblib.load(REGRESSION_MODEL_PATH)
        return self._regression_bundle

    def predict_clasificacion(self, presupuesto_usd: float, impacto_social: float, edad_promedio: float) -> str:
        bundle = self._load_classification_bundle()
        model = bundle["model"]
        features = bundle["features"]

        row = {
            "Presupuesto_USD": presupuesto_usd,
            "Impacto_Social": impacto_social,
            "Edad_Promedio": edad_promedio,
        }
        X = pd.DataFrame([row])[features]
        prediction = model.predict(X)[0]

        probabilidades = {}
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(X)[0]
            probabilidades = {
                clase: round(float(p), 4) for clase, p in zip(model.classes_, proba)
            }

        return {"categoria": str(prediction), "probabilidades": probabilidades}

    def predict_regresion(self, provincia: str, impacto_social: float, edad_promedio: float) -> float:
        bundle = self._load_regression_bundle()
        model = bundle["model"]
        dummy_columns = bundle["dummy_columns"]
        provincias = bundle["provincias"]

        if provincia not in provincias:
            raise ValueError(
                f"Provincia '{provincia}' desconocida. Opciones validas: {provincias}"
            )

        row = {"Provincia": provincia, "Impacto_Social": impacto_social, "Edad_Promedio": edad_promedio}
        X = pd.get_dummies(pd.DataFrame([row]), columns=["Provincia"])
        X = X.reindex(columns=dummy_columns, fill_value=0)

        prediction = model.predict(X)[0]
        return {"presupuesto_estimado": round(float(prediction), 2)}

    def get_provincias(self):
        bundle = self._load_regression_bundle()
        return bundle["provincias"]


predict_service = PredictService()
