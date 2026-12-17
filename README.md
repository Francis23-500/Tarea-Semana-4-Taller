# Tarea Semana 4 - Proyecto modular en POO

Estudiante: Hamilton Romero Novoa

En esta tarea hice un sistema sencillo de un restaurante especialmente una picanteria en python pero esta vez organizado en carpetas para que cada parte tenga su propia funcion. En la carpeta modelos puse las clases Producto y Cliente que son las que guardan la informacion y en la carpeta servicios puse la clase Restaurante que es la que administra todo y se encarga de registrar y mostrar los productos y los clientes el archivo main.py es el que arranca el programa y desde ahi importo las clases de las otras carpetas creo el restaurante le agrego unos productos y unos clientes y al final muestro toda la informacion en la consolaaaa

La estructura me quedo asi:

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

Separar el proyecto de esta forma al principio parecia mas trabajo pero despues me di cuenta de que se entiende mucho mejor porque ya no esta todo amontonado en un solo archivo si algo falla con un producto me voy directo a su archivo y si mas adelante quiero agregar otra clase solo creo otro archivo sin dañar lo que ya tengo funcionando. Para mi esa es la ventaja de modularizar el software porque el codigo queda mas ordenado y mas facil de mantener.
