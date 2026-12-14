from decimal import Decimal, ROUND_HALF_UP
from rutacolca.politica import LIMITE_AGENTE, MOTIVOS

TOPE_MONTO = Decimal("10") * Decimal("1000")
CENTAVOS = Decimal("0.01")


def calcular_reembolso(monto_pagado, horas_antes, motivo, correo_cliente=""):
    """Calcula reembolso, porcentaje y derivación a supervisor sin efectos secundarios."""
    _ = correo_cliente

    monto = Decimal(str(monto_pagado))
    horas = Decimal(str(horas_antes))

    if monto <= Decimal("0") or monto > TOPE_MONTO or horas < Decimal("0"):
        raise ValueError("Entrada fuera de rango")
    if motivo not in MOTIVOS:
        raise ValueError("Motivo desconocido")

    if motivo != "cliente" or horas >= Decimal("72"):
        porcentaje = 100
    elif horas >= Decimal("24"):
        porcentaje = 50
    else:
        porcentaje = 0

    monto_reembolso = (monto * Decimal(porcentaje) / Decimal("100")).quantize(
        CENTAVOS, rounding=ROUND_HALF_UP
    )

    return {
        "monto": monto_reembolso,
        "porcentaje": porcentaje,
        "requiere_supervisor": monto_reembolso > LIMITE_AGENTE,
    }