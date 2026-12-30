"""Patrón Builder (armado) y Observer (aviso de pedidos confirmados)"""
from abc import ABC, abstractmethod

from .dominio import Cliente, Linea, Pedido, Producto
from .precios import Descuento, SinDescuento


class PedidoBuilder:
    """Construye un Pedido paso a paso y valida antes de entregarlo"""
    def __init__(self, cliente: Cliente):
        self._cliente = cliente
        self._lineas = {}
        self._descuento = SinDescuento()

    def agregar(self, producto: Producto, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        previa = self._lineas.get(producto.codigo)
        total = cantidad + (previa.cantidad if previa else 0)
        self._lineas[producto.codigo] = Linea(producto, total)
        return self

    def con_descuento(self, descuento: Descuento):
        self._descuento = descuento
        return self

    def construir(self) -> Pedido:
        if not self._lineas:
            raise ValueError("El pedido no tiene productos")
        lineas = tuple(self._lineas.values())
        total = self._descuento.aplicar(sum(l.subtotal for l in lineas))
        return Pedido(self._cliente, lineas, total)


class ObservadorPedido(ABC):
    """Reacciona cuando un pedido se confirma"""
    @abstractmethod
    def pedido_confirmado(self, pedido: Pedido) -> None: ...


class ProcesadorPedidos:
    """Descuenta inventario y publica el evento"""
    def __init__(self, inventario, observadores):
        self._inventario = inventario
        self._observadores = list(observadores)

    def procesar(self, pedido: Pedido) -> None:
        self._inventario.retirar(pedido.lineas)
        for observador in self._observadores:
            observador.pedido_confirmado(pedido)
