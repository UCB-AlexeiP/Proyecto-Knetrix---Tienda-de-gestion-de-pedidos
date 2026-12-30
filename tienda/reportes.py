"""Reporte de ventas alimentado por eventos (Observer)"""
from collections import Counter
from decimal import Decimal

from .pedidos import ObservadorPedido


class ReporteVentas(ObservadorPedido):
    """Acumula las ventas confirmadas"""
    def __init__(self):
        self._pedidos = 0
        self._ingresos = Decimal("0")
        self._unidades = Counter()

    def pedido_confirmado(self, pedido):
        self._pedidos += 1
        self._ingresos += pedido.total
        for l in pedido.lineas:
            self._unidades[l.producto.nombre] += l.cantidad

    def resumen(self) -> str:
        filas = [f"Pedidos: {self._pedidos}", f"Ingresos: Bs {self._ingresos:.2f}"]
        filas += [f"  {n}: {c} u." for n, c in self._unidades.most_common()]
        return "\n".join(filas)
