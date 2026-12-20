class Producto:
    """Representa un producto del catálogo."""

    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def actualizar_disponibilidad(self, disponible):
        self.disponible = disponible

    def __str__(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.codigo} | {self.nombre} | {self.categoria} | ${self.precio:.2f} | {estado}"
