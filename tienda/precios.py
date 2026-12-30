"""Patrón Strategy: políticas de descuento intercambiables"""
from abc import ABC, abstractmethod
from decimal import Decimal


class Descuento(ABC):
    """Contrato de una política de descuento"""
    @abstractmethod
    def aplicar(self, subtotal: Decimal) -> Decimal: ...


class SinDescuento(Descuento):
    """Cobra el subtotal completo"""
    def aplicar(self, subtotal):
        return subtotal


class DescuentoPorcentaje(Descuento):
    """Rebaja un porcentaje del subtotal"""
    def __init__(self, porcentaje: int):
        if not 0 <= porcentaje <= 100:
            raise ValueError("Porcentaje fuera de rango")
        self._factor = Decimal(100 - porcentaje) / 100

    def aplicar(self, subtotal):
        return (subtotal * self._factor).quantize(Decimal("0.01"))
