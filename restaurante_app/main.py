# Este es el archivo principal, aqui importo las clases y ejecuto el programa
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

mi_restaurante = Restaurante("Picanteria el Rey")

# contador para los productos (al final no lo use)
contador = 0

# Aqui creo los productos y los clientes
producto1 = Producto("Encebollado", 2.50, "Plato principal")
producto2 = Producto("Bandera", 4, "Plato secundario")
producto3 = Producto("Limonada", 1, "Bebida")
cliente1 = Cliente("Hamilton Romero", "2301456789")
cliente2 = Cliente("Angie Velastegui", "2305678912")

# Aqui los registro en el restaurante
mi_restaurante.registrar_producto(producto1)
mi_restaurante.registrar_producto(producto2)
mi_restaurante.registrar_producto(producto3)
mi_restaurante.registrar_cliente(cliente1)
mi_restaurante.registrar_cliente(cliente2)

# Aqui muestro todo en la consola
mi_restaurante.mostrar_productos()
print("")
mi_restaurante.mostrar_clientes()
