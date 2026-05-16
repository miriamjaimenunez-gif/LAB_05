# test_reserva.py

import pytest
from unittest.mock import MagicMock
from reserva import BuscadorReservas, ProveedorExternoService, ProviderTimeoutException

def test_confirmar_disponibilidad_exitosa():
    # 1. ARRANGE (Organizar): Preparamos el simulacro (Mock) con datos exitosos
    proveedor_mock = MagicMock(spec=ProveedorExternoService)
    respuesta_exitosa = {"estado": "disponible", "cupos": 5}
    proveedor_mock.consultar_api_proveedor.return_value = respuesta_exitosa
    buscador = BuscadorReservas(proveedor_service=proveedor_mock)

    # 2. ACT (Actuar): Ejecutamos la función que queremos probar
    resultado = buscador.confirmar_disponibilidad(destino="Cusco", fecha="2026-07-15")

    # 3. ASSERT (Afirmar): Verificamos que el resultado sea el esperado (True)
    assert resultado is True
    proveedor_mock.consultar_api_proveedor.assert_called_once_with("Cusco", "2026-07-15")

def test_confirmar_disponibilidad_sin_cupos():
    # 1. ARRANGE: Preparamos el simulacro indicando que hay 0 cupos disponibles
    proveedor_mock = MagicMock(spec=ProveedorExternoService)
    respuesta_vacia = {"estado": "disponible", "cupos": 0}
    proveedor_mock.consultar_api_proveedor.return_value = respuesta_vacia
    buscador = BuscadorReservas(proveedor_service=proveedor_mock)

    # 2. ACT
    resultado = buscador.confirmar_disponibilidad(destino="Ayacucho", fecha="2026-12-24")

    # 3. ASSERT: Verificamos que devuelva False por falta de cupos
    assert resultado is False

def test_control_error_timeout_proveedor():
    # 1. ARRANGE: Simulamos un fallo o timeout forzando al Mock a lanzar una excepción
    proveedor_mock = MagicMock(spec=ProveedorExternoService)
    proveedor_mock.consultar_api_proveedor.side_effect = Exception("Timeout de Red")
    buscador = BuscadorReservas(proveedor_service=proveedor_mock)

    # 2. ACT & 3. ASSERT: Comprobamos que el sistema capture el fallo de forma segura
    with pytest.raises(ProviderTimeoutException) as contexto_error:
        buscador.confirmar_disponibilidad(destino="Lima", fecha="2026-06-01")
        
        assert "El servicio del proveedor externo no responde." in str(context_error.value)