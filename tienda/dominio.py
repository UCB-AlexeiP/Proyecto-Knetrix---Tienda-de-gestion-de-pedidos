"""Entidades del negocio, sin dependencias de otras capas"""
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Producto:
    """Producto del catálogo"""
    codigo: str
    nombre: str
    precio: Decimal

    def __post_init__(self):
        if not self.codigo or not self.nombre:
            raise ValueError("Código y nombre son obligatorios")
        if not self.precio.is_finite() or self.precio <= 0:
            raise ValueError("El precio debe ser mayor a cero")


@dataclass(frozen=True)
class Cliente:
    """Destinatario de un pedido"""
    nombre: str
    email: str
    telefono: str


@dataclass(frozen=True)
class Linea:
    """Producto y cantidad dentro de un pedido"""
    producto: Producto
    cantidad: int

    @property
    def subtotal(self) -> Decimal:
        return self.producto.precio * self.cantidad


@dataclass(frozen=True)
class Pedido:
    """Pedido ya validado e inmutable"""
    cliente: Cliente
    lineas: tuple
    total: Decimal
