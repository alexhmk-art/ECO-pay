
import pytest
from eco_pay import procesar_pago


def test_pago_correcto():
    resultado = procesar_pago(100, "CTA001", "CTA002")

    assert resultado["estado"] == "APROBADO"
    assert resultado["monto"] == 100


def test_monto_negativo():
    with pytest.raises(ValueError):
        procesar_pago(-50, "CTA001", "CTA002")


def test_monto_cero():
    with pytest.raises(ValueError):
        procesar_pago(0, "CTA001", "CTA002")


def test_cuenta_origen_vacia():
    with pytest.raises(ValueError):
        procesar_pago(100, "", "CTA002")


def test_cuenta_destino_vacia():
    with pytest.raises(ValueError):
        procesar_pago(100, "CTA001", "")
