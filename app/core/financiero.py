"""Cálculos del perfil financiero y capacidad patrimonial."""

from pydantic import BaseModel, Field


class PerfilFinanciero(BaseModel):
    """Datos validados del perfil patrimonial avanzado."""

    edad: int = Field(default=33, ge=18, le=100)
    ingreso_neto_mensual: float = Field(default=1710, ge=0)
    bruto_anual: float = Field(default=24000, ge=0)
    tipo_contrato: str = "Indefinido"
    antiguedad_anos: float = Field(default=1, ge=0)
    ahorro_disponible: float = Field(default=6500, ge=0)
    gastos_fijos: float = Field(default=600, ge=0)
    capacidad_ahorro_mensual: float = Field(default=650, ge=0)
    deudas: float = Field(default=0, ge=0)
    patrimonio_neto: float = 6500
    objetivo_principal: str = "Libertad financiera y vida tranquila"
    estabilidad_laboral: str = "Alta"
    riesgo_financiero: str = "Bajo"

    @property
    def capacidad_ahorro(self) -> float:
        """Compatibilidad con el perfil de Fase 1."""
        return self.ingreso_neto_mensual - self.gastos_fijos


def capacidad_hipotecaria(ingresos: float, deudas_mensuales: float = 0, interes: float = 3.5,
                          plazo_anios: int = 30, ratio_maximo: float = 30) -> float:
    """Estima capital financiable desde una cuota prudente máxima."""
    if ingresos < 0 or deudas_mensuales < 0 or not 0 < ratio_maximo <= 100 or plazo_anios <= 0:
        raise ValueError("Datos de capacidad hipotecaria no válidos.")
    cuota = max(0, ingresos * ratio_maximo / 100 - deudas_mensuales)
    meses = plazo_anios * 12
    tasa = interes / 100 / 12
    return cuota * meses if tasa == 0 else cuota * (1 - (1 + tasa) ** -meses) / tasa


def colchon_seguridad_meses(ahorro: float, gastos_fijos: float) -> float:
    """Calcula los meses cubiertos por el ahorro líquido."""
    if ahorro < 0 or gastos_fijos < 0:
        raise ValueError("Ahorro y gastos no pueden ser negativos.")
    return ahorro / gastos_fijos if gastos_fijos else float("inf")


def analizar_perfil(perfil: PerfilFinanciero) -> dict[str, float | str]:
    """Deriva capacidad hipotecaria, colchón y alertas del perfil."""
    capacidad = capacidad_hipotecaria(perfil.ingreso_neto_mensual, perfil.deudas)
    colchon = colchon_seguridad_meses(perfil.ahorro_disponible, perfil.gastos_fijos)
    ratio_ahorro = perfil.capacidad_ahorro_mensual / perfil.ingreso_neto_mensual * 100 if perfil.ingreso_neto_mensual else 0
    alertas = []
    if colchon < 6: alertas.append("Colchón inferior a 6 meses")
    if ratio_ahorro < 20: alertas.append("Ratio de ahorro inferior al 20 %")
    if perfil.deudas > 0: alertas.append("Existen deudas pendientes")
    return {"capacidad_hipotecaria_estimada": round(capacidad, 2),
            "colchon_seguridad_meses": round(colchon, 2), "ratio_ahorro": round(ratio_ahorro, 2),
            "alertas": alertas, "proxima_accion": "Pedir más datos" if alertas else "Vigilar oportunidades"}
