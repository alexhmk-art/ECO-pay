
from eco_pay import procesar_pago
from base_datos import SALDOS_DB, debitar_saldo, reiniciar_saldos

def test_integracion_pago_exitoso():
    reiniciar_saldos()

    res = procesar_pago(200.0, "CTA001", "CODIGO_ECO2026")

    assert res["estado"] == "APROBADO"

    saldo_inicial = SALDOS_DB["CTA001"]

    resultado = debitar_saldo("CTA001", 200.0)

    assert resultado is True
    assert SALDOS_DB["CTA001"] == saldo_inicial - 200.0
