"""Patrón Facade: punto de entrada único y ensamblado de dependencias"""
from .dominio import Cliente, Producto
from .inventario import Inventario
from .notificaciones import NotificadorEmail, NotificadorSms
from .pedidos import PedidoBuilder, ProcesadorPedidos
from .precios import DescuentoPorcentaje, SinDescuento
from .reportes import ReporteVentas


class TiendaFacade:
    """Expone los casos de uso a cualquier interfaz (GUI, API, pruebas)"""
    def __init__(self, salida=print):
        self._inventario = Inventario()
        self._reporte = ReporteVentas()
        self._procesadores = {
            canal: ProcesadorPedidos(self._inventario, [self._reporte, clase(salida)])
            for canal, clase in (("email", NotificadorEmail), ("sms", NotificadorSms))
        }

    def registrar_producto(self, codigo, nombre, precio, stock):
        self._inventario.registrar(Producto(codigo, nombre, precio), stock)

    def reponer(self, codigo, cantidad):
        self._inventario.reponer(codigo, cantidad)

    def crear_pedido(self, nombre, email, telefono, items, canal="email", descuento=0):
        """items: lista de tuplas (codigo, cantidad)."""
        builder = PedidoBuilder(Cliente(nombre, email, telefono))
        for codigo, cantidad in items:
            builder.agregar(self._inventario.buscar(codigo), cantidad)
        builder.con_descuento(
            DescuentoPorcentaje(descuento) if descuento else SinDescuento())
        pedido = builder.construir()
        self._procesadores[canal].procesar(pedido)
        return pedido

    def inventario(self) -> str:
        filas = [f"{p.codigo} | {p.nombre} | Bs {p.precio:.2f} | stock {s}"
                 for p, s in self._inventario.listar()]
        return "\n".join(filas) or "Inventario vacío"

    def reporte(self) -> str:
        return self._reporte.resumen()
