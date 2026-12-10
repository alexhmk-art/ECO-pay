
"""Modulo de procesamiento de pagos ECO-Pay"""

def procesar_pago(monto, cuenta_origen, cuenta_destino):

    # Validar que el monto sea positivo
    if not isinstance(monto, (int, float)) or monto <= 0:
        raise ValueError("El monto debe ser positivo.")

    # Validar cuenta de origen
    if not isinstance(cuenta_origen, str) or not cuenta_origen.strip():
        raise ValueError("La cuenta de origen no puede estar vacia.")

    # Validar cuenta de destino
    if not isinstance(cuenta_destino, str) or not cuenta_destino.strip():
        raise ValueError("La cuenta de destino no puede estar vacia.")

    return {
        "estado": "APROBADO",
        "monto": monto,
        "cuenta_origen": cuenta_origen,
        "cuenta_destino": cuenta_destino
    }
