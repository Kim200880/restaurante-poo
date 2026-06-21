from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():

    restaurante = Restaurante("Restaurante El Buen Sabor")

    producto1 = Producto("Pizza", "Plato fuerte", 8.50)
    producto2 = Producto("Limonada", "Bebida", 2.00)
    producto3 = Producto("Ensalada", "Entrada", 3.50)

    cliente1 = Cliente("Abigail Cando", "0961031277")
    cliente2 = Cliente("Yineth Cando", "0982078733")

    restaurante.registrar_producto(producto1)
    restaurante.registrar_producto(producto2)
    restaurante.registrar_producto(producto3)

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    print("===== SISTEMA DE GESTIÓN DE RESTAURANTE =====")
    print("Nombre:", restaurante.nombre)

    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()