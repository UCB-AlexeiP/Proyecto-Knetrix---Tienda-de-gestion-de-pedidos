"""Factory Method (canales), Adapter (SMS externo) y Observer (avisos)"""
from abc import ABC, abstractmethod

from .pedidos import ObservadorPedido


class Canal(ABC):
    """Contrato común de envío"""
    @abstractmethod
    def enviar(self, cliente, mensaje: str) -> None: ...


class CanalEmail(Canal):
    """Envío de correo simulado"""
    def __init__(self, salida):
        self._salida = salida

    def enviar(self, cliente, mensaje):
        self._salida(f"[Email a {cliente.email}] {mensaje}")


class ProveedorSmsExterno:
    """Simula una librería de terceros que no podemos modificar"""
    def __init__(self, salida):
        self._salida = salida

    def send_text(self, phone_number: str, body: str):
        self._salida(f"[SMS a {phone_number}] {body}")


class AdaptadorSms(Canal):
    """Adapter: traduce Canal.enviar a la API del proveedor"""
    def __init__(self, proveedor: ProveedorSmsExterno):
        self._proveedor = proveedor

    def enviar(self, cliente, mensaje):
        self._proveedor.send_text(cliente.telefono, mensaje)


class Notificador(ObservadorPedido):
    """Creador abstracto: las subclases deciden qué Canal instanciar"""
    def __init__(self, salida):
        self._salida = salida

    @abstractmethod
    def crear_canal(self) -> Canal: ...

    def pedido_confirmado(self, pedido):
        self.crear_canal().enviar(
            pedido.cliente,
            f"{pedido.cliente.nombre}, pedido confirmado. Total: Bs {pedido.total:.2f}")


class NotificadorEmail(Notificador):
    """Crea el canal de correo."""
    def crear_canal(self):
        return CanalEmail(self._salida)


class NotificadorSms(Notificador):
    """Crea el canal SMS adaptado"""
    def crear_canal(self):
        return AdaptadorSms(ProveedorSmsExterno(self._salida))
