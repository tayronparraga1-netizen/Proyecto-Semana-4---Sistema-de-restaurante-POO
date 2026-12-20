from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Creación de instancias con datos ficticios.
    restaurante = Restaurante("Sabores del Ecuador")
    productos = [
        Producto("P01", "Encebollado", "Plato fuerte", 3.50),
        Producto("P02", "Seco de pollo", "Plato fuerte", 4.75),
        Producto("P03", "Jugo de mora", "Bebida", 1.50),
        Producto("P04", "Tres leches", "Postre", 2.25),
    ]
    clientes = [
        Cliente("C01", "Ana Torres", 1),
        Cliente("C02", "Carlos Mendoza", 3),
    ]

    for producto in productos:
        restaurante.registrar_producto(producto)
    for cliente in clientes:
        restaurante.registrar_cliente(cliente)

    # Simulación de disponibilidad y consumos, sin menú interactivo.
    productos[3].actualizar_disponibilidad(False)
    print("=" * 60)
    print("SISTEMA DE GESTIÓN DE RESTAURANTE")
    print(restaurante)
    restaurante.mostrar_catalogo()

    restaurante.registrar_consumo("C01", "P01", 2)
    restaurante.registrar_consumo("C01", "P03", 2)
    restaurante.registrar_consumo("C02", "P02", 1)
    restaurante.registrar_consumo("C02", "P03", 1)

    if not restaurante.registrar_consumo("C02", "P04", 1):
        print("\nAviso: no se pudo registrar el postre (agotado).")

    restaurante.mostrar_clientes()
    print("=" * 60)


if __name__ == "__main__":
    main()
