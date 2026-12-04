Python
"""Módulo de consulta segura de registros Modbus para el medidor TUF-2000M.

Basado en el mapeo de memoria del Escenario 3 (Tarea 3).
"""

MODBUS_TUF = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

INTENTOS_MAXIMOS = 3


def consultar_mapa_modbus() -> None:
    """Consulta de forma segura un registro Modbus con límite de intentos."""
    intentos = 0
    print("=== SISTEMA DE CONSULTA DE REGISTROS MODBUS (TUF-2000M) ===")
    print("Registros disponibles: 0x01, 0x03, 0x09\n")

    while intentos < INTENTOS_MAXIMOS:
        registro = input(
            "Ingrese la dirección hexadecimal del registro a consultar: "
        ).strip()
        datos_registro = MODBUS_TUF.get(registro)

        if datos_registro:
            print(f"\n[ÉXITO] ¡Registro encontrado en la dirección {registro}!")
            print(f"Unidad de medida: {datos_registro.get('unit')}")
            print(f"Factor de escala: {datos_registro.get('multiplier')}")
            print(f"Tipo de registro: {datos_registro.get('modbus_type')}\n")
            break

        intentos += 1
        print(f"[AVISO] Dirección '{registro}' no encontrada en el mapa.")
        print(f"Intento {intentos} de {INTENTOS_MAXIMOS}.\n")

        if intentos >= INTENTOS_MAXIMOS:
            print(
                "[ERROR CRÍTICO] Límite de intentos alcanzado. "
                "Bloqueando terminal por seguridad."
            )


if __name__ == "__main__":
    consultar_mapa_modbus()