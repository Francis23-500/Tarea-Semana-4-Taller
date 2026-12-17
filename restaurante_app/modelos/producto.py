# Aqui cree la clase Producto, representa un plato o bebida del restaurante
class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Aqui defino como se muestra el producto cuando lo imprimo
    def __str__(self):
        return self.nombre + " - $" + str(self.precio) + " (" + self.categoria + ")"
