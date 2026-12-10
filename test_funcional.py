
from eco_pay import procesar_pago
from base_datos import debitar_saldo, reiniciar_saldos

def test_flujo_e2e_matricula():
    reiniciar_saldos()

    res = procesar_pago(50.0, "CTA001", "CODIGO_ECO2026")

    assert res["estado"] == "APROBADO"

    resultado = debitar_saldo("CTA001", 50.0)

    assert resultado is True
