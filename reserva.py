# reserva.py

class ProviderTimeoutException(Exception):
    #Excepción para controlar caídas o retrasos del proveedor
    pass

class ProveedorExternoService:
    def consultar_api_proveedor(self, destino: str, fecha: str) -> dict:
        #Simula una llamada real a una API externa.
        pass 

class BuscadorReservas:
    def __init__(self, proveedor_service: ProveedorExternoService):
        self.proveedor_service = proveedor_service

    def confirmar_disponibilidad(self, destino: str, fecha: str) -> bool:
        #Evalúa respuestas de la API. Lanza excepciones en caso de timeout.
        if not destino or not fecha:
            return False
            
        try:
            respuesta = self.proveedor_service.consultar_api_proveedor(destino, fecha)
        except Exception:
            raise ProviderTimeoutException("El servicio del proveedor externo no responde.")

        if respuesta.get("estado") == "disponible" and respuesta.get("cupos", 0) > 0:
            return True
            
        return False