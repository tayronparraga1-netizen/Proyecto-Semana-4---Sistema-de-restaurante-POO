class Cliente:
    """Representa un cliente y los productos que ha solicitado."""

    def __init__(self, codigo, nombre, mesa):
        self.codigo = codigo
        self.nombre = nombre
        self.mesa = mesa
        self.pedido = []

    def solicitar_producto(self, producto, cantidad):
        # Solo se aceptan productos disponibles y cantidades positivas.
        if not producto.disponible or type(cantidad) is not int or cantidad <= 0:
            return False
        self.pedido.append((producto, cantidad))
        return True

    def calcular_total(self):
        total = sum(producto.precio * cantidad for producto, cantidad in self.pedido)
        return round(total, 2)

    def mostrar_consumo(self):
        print(self)
        if not self.pedido:
            print("  Sin productos solicitados.")
        for producto, cantidad in self.pedido:
            print(f"  {cantidad} x {producto.nombre}: ${producto.precio * cantidad:.2f}")
        print(f"  Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | Mesa {self.mesa}"
