from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Coordina las operaciones con los modelos del restaurante."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def buscar_cliente(self, codigo):
        for cliente in self.clientes:
            if cliente.codigo == codigo:
                return cliente
        return None

    def registrar_producto(self, producto: Producto):
        if self.buscar_producto(producto.codigo) is not None:
            return False
        self.productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente):
        if self.buscar_cliente(cliente.codigo) is not None:
            return False
        self.clientes.append(cliente)
        return True

    def registrar_consumo(self, codigo_cliente, codigo_producto, cantidad):
        # El servicio busca los objetos y delega el pedido al cliente.
        cliente = self.buscar_cliente(codigo_cliente)
        producto = self.buscar_producto(codigo_producto)
        if cliente is None or producto is None:
            return False
        return cliente.solicitar_producto(producto, cantidad)

    def mostrar_catalogo(self):
        print("\nCATÁLOGO DE PRODUCTOS")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print("\nCLIENTES REGISTRADOS Y CONSUMOS")
        for cliente in self.clientes:
            cliente.mostrar_consumo()

    def __str__(self):
        return f"{self.nombre} | Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
