"""Catálogo y existencias en memoria"""


class Inventario:
    """Única responsabilidad: productos y su stock"""
    def __init__(self):
        self._productos = {}
        self._stock = {}

    def registrar(self, producto, stock: int):
        if producto.codigo in self._productos:
            raise ValueError("Ya existe un producto con ese código")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        self._productos[producto.codigo] = producto
        self._stock[producto.codigo] = stock

    def buscar(self, codigo):
        if codigo not in self._productos:
            raise ValueError(f"Producto inexistente: {codigo}")
        return self._productos[codigo]

    def reponer(self, codigo, cantidad: int):
        self.buscar(codigo)
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        self._stock[codigo] += cantidad

    def retirar(self, lineas):
        """Todo o nada: valida todas las líneas antes de descontar"""
        for l in lineas:
            if l.cantidad > self._stock[l.producto.codigo]:
                raise ValueError(f"Stock insuficiente de {l.producto.nombre}")
        for l in lineas:
            self._stock[l.producto.codigo] -= l.cantidad

    def listar(self):
        return [(p, self._stock[c]) for c, p in self._productos.items()]
