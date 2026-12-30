# Sistema de gestión de pedidos
El backend de una tienda en línea: registrar productos, procesar pedidos, controlar el stock,
notificar al cliente y ver las ventas. Tiene una ventana sencilla para probarlo. Los datos viven en memoria


# Patrones usados:
1. Builder (Creacional) -> Arma el pedido paso a paso porque solo crea un pedido si es valido
2. Factory method (creacional) -> Cada notificador crea su canal porque agregar un canal no cambia los que ya existen
3. Adapter (estructurak) -> Conecta el proveedor de SMS porque su metodo es distinto y no se puede modificar
4. Facade (estructural) -> Es una sola puerta de entrada porque la ventana no conoce los detalles internos
5. Strategy (comportamiento) -> Descuentos intercambiables, porque se hacen nuevas reglas sin afectar al pedido 
6. Observer (comportamiento) -> El procesador no depende de ellos, porque avisa al reporte y al notificador

# Principios:
SOLID: cada clase tiene una tarea y se extiende agregando clases. El procesador y el pedido dependen de abstracciones
KISS y YAGNI: sin base de datos ni pagos
DRY: cada regla está escrita en un solo lugar

# Limitaciones:
No maneja concurrencias, si falla una notificacion, el stock ya quedo desconectado

