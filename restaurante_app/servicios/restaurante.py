# Aqui cree la clase Restaurante, administra los productos y los clientes
class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Aqui recorro e imprimo los productos que registre
    def mostrar_productos(self):
        print("Productos del restaurante " + self.nombre + ":")
        for producto in self.productos:
            print("- " + str(producto))

    # Aqui recorro e imprimo los clientes que registre
    def mostrar_clientes(self):
        print("Clientes registrados:")
        for cliente in self.clientes:
            print("- " + str(cliente))
