# Tarea Semana 4 - Organizacion modular de un proyecto en POO

Estudiante: Hamilton Romero Novoa

En esta tarea hice un sistema basico de un restaurante en Python pero esta vez organizado en modulos, o sea separando el codigo en carpetas y archivos segun lo que hace cada parte. La idea no era hacer algo complejo sino mostrar que entiendo como separar responsabilidades y como comunicar los archivos usando importaciones.

## Lo que hice

- En la carpeta `modelos` puse las clases que representan las cosas del restaurante. En `producto.py` esta la clase Producto y en `cliente.py` esta la clase Cliente. Cada una tiene su constructor, sus atributos y un metodo `__str__` para mostrarse bonito.
- En la carpeta `servicios` esta `restaurante.py` con la clase Restaurante, que es la que administra todo. Guarda los productos y los clientes en listas y tiene metodos para registrarlos y mostrarlos.
- En `main.py` importo las tres clases, creo el restaurante, agrego unos productos y clientes y muestro todo en la consola.

## Estructura del proyecto

```
restaurante_app/
    modelos/
        producto.py
        cliente.py
    servicios/
        restaurante.py
    main.py
README.md
```

## Reflexion

Separar el proyecto en carpetas al principio parece mas trabajo pero despues se entiende mejor, porque cada archivo tiene una sola tarea y no se mezcla todo en un solo lugar. Los modelos solo guardan la informacion, el servicio se encarga de administrarla y el main solo junta todo y lo ejecuta.

Para mi esto hace que el codigo sea mas facil de leer y de arreglar, porque si algo falla con un producto me voy directo a su archivo. Tambien es mas facil de ampliar, por ejemplo si despues quiero agregar otra clase solo creo otro archivo en modelos sin dañar lo demas.
