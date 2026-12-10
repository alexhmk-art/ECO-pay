
# Saldos iniciales de las cuentas
SALDOS_DB = {
    "CTA001": 5000,
    "CTA002": 3000
}


def debitar_saldo(cuenta, monto):

    if cuenta not in SALDOS_DB:
        raise ValueError("Cuenta no encontrada.")

    if monto <= 0:
        raise ValueError("El monto debe ser positivo.")

    if SALDOS_DB[cuenta] < monto:
        raise ValueError("Saldo insuficiente.")

    SALDOS_DB[cuenta] -= monto

    return True


def reiniciar_saldos():

    SALDOS_DB["CTA001"] = 5000
    SALDOS_DB["CTA002"] = 3000
