"""Interfaz en Tkinter"""
import tkinter as tk
from decimal import Decimal, InvalidOperation

from tienda.fachada import TiendaFacade


class Ventana(tk.Tk):
    """Solo captura datos y muestra resultados, donde la lógica vive en la fachada"""
    CAMPOS = {"Código": "KC-5", "Nombre": "Brazo colaborativo KC-5", "Precio": "175000", "Cantidad": "5",
              "Cliente": "Planta Andina", "Email": "compras@planta.example", "Teléfono": "70000000",
              "Descuento %": "0"}

    def __init__(self):
        super().__init__()
        self.title("Gestión de pedidos")
        self.campos = {}
        for fila, (etiqueta, valor) in enumerate(self.CAMPOS.items()):
            tk.Label(self, text=etiqueta).grid(row=fila, column=0, sticky="w", padx=8)
            entrada = tk.Entry(self, width=28)
            entrada.insert(0, valor)
            entrada.grid(row=fila, column=1, pady=1)
            self.campos[etiqueta] = entrada
        self.canal = tk.StringVar(value="email")
        tk.OptionMenu(self, self.canal, "email", "sms").grid(row=8, column=1, sticky="w")
        tk.Label(self, text="Notificar por").grid(row=8, column=0, sticky="w", padx=8)

        botones = tk.Frame(self)
        botones.grid(row=9, column=0, columnspan=2, pady=6)
        for texto, accion in (("Registrar producto", self.registrar),
                              ("Reponer stock", self.reponer),
                              ("Crear pedido", self.pedir),
                              ("Ver inventario", lambda: self.log(self.tienda.inventario())),
                              ("Ver reporte", lambda: self.log(self.tienda.reporte()))):
            tk.Button(botones, text=texto,
                      command=lambda a=accion: self.ejecutar(a)).pack(side="left", padx=2)
        self.salida = tk.Text(self, width=75, height=14)
        self.salida.grid(row=10, column=0, columnspan=2, padx=8, pady=8)
        self.tienda = TiendaFacade(self.log)

    def valor(self, campo):
        return self.campos[campo].get().strip()

    def log(self, texto):
        self.salida.insert("end", texto + "\n")
        self.salida.see("end")

    def ejecutar(self, accion):
        try:
            accion()
        except InvalidOperation:
            self.log("No ejecutado: el precio debe ser un número")
        except ValueError as error:
            self.log(f"No ejecutado: {error}")

    def registrar(self):
        self.tienda.registrar_producto(self.valor("Código"), self.valor("Nombre"),
                                       Decimal(self.valor("Precio")),
                                       int(self.valor("Cantidad")))
        self.log("Paso ejecutado: producto registrado")

    def reponer(self):
        self.tienda.reponer(self.valor("Código"), int(self.valor("Cantidad")))
        self.log("Paso ejecutado: stock repuesto")

    def pedir(self):
        pedido = self.tienda.crear_pedido(
            self.valor("Cliente"), self.valor("Email"), self.valor("Teléfono"),
            [(self.valor("Código"), int(self.valor("Cantidad")))],
            self.canal.get(), int(self.valor("Descuento %")))
        self.log(f"Paso ejecutado: pedido procesado (Bs {pedido.total:.2f})")


if __name__ == "__main__":
    Ventana().mainloop()
