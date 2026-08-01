from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.predict_service import ModelNotFoundError, predict_service

router = APIRouter(prefix="/predict", tags=["predict"])


class ClasificacionRequest(BaseModel):
    presupuesto_usd: float = Field(..., gt=0, description="Presupuesto en USD")
    impacto_social: float = Field(..., ge=0, le=10, description="Indice de impacto social (0-10)")
    edad_promedio: float = Field(..., gt=0, description="Edad promedio de los beneficiarios")


class ClasificacionResponse(BaseModel):
    categoria: str
    probabilidades: dict


class RegresionRequest(BaseModel):
    provincia: str = Field(..., description="Provincia del proyecto")
    impacto_social: float = Field(..., ge=0, le=10, description="Indice de impacto social (0-10)")
    edad_promedio: float = Field(..., gt=0, description="Edad promedio de los beneficiarios")


class RegresionResponse(BaseModel):
    presupuesto_estimado: float


@router.post("/clasificacion", response_model=ClasificacionResponse)
def predecir_clasificacion(payload: ClasificacionRequest):
    try:
        return predict_service.predict_clasificacion(
            presupuesto_usd=payload.presupuesto_usd,
            impacto_social=payload.impacto_social,
            edad_promedio=payload.edad_promedio,
        )
    except ModelNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))


@router.post("/regresion", response_model=RegresionResponse)
def predecir_regresion(payload: RegresionRequest):
    try:
        return predict_service.predict_regresion(
            provincia=payload.provincia,
            impacto_social=payload.impacto_social,
            edad_promedio=payload.edad_promedio,
        )
    except ModelNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/provincias")
def listar_provincias():
    try:
        return {"provincias": predict_service.get_provincias()}
    except ModelNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
