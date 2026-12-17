# Aqui cree la clase Cliente, representa a una persona que consume en el restaurante
class Cliente:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    # Aqui defino como se muestra el cliente cuando lo imprimo
    def __str__(self):
        return self.nombre + " (Cedula: " + self.cedula + ")"
