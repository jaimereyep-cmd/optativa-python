# Sistema de gestion para una fruteria.

productos = ["manzanas", "platanos", "naranjas", "kiwis", "fresas"]

info_tienda = ("Fruteria La Huerta", "Calle Mayor 12", "912345678", 2010)

precios = {"manzanas":1.50, "platanos": 2.10, "naranjas": 1.20, "kiwis": 3.45, "fresas": 2.80}

while True: 
    
    print("---Sistema de gestion de la fruteria---")
    print("1. Gestion de Lista (Productos)")
    print("2. Consulta de Tupla (Informacion de la Tienda)")
    print("3. Gestion de Diccionario (Precio por kilo)")
    print("4. Salir del sistema")

    try:
    
        opcion = int(input("Introduce una opcion: "))

        match opcion:
           
           case 1:
              print("a) Consultar los productos y la cantidad total almacenada")
              print("b) Agregar producto")
              print("c) Cambiar producto")
              print("d) Eliminar producto")
              
              sub_opcion = input("Introduce una opcion: ")

              match sub_opcion:

                 case "a":
                    print(productos)
                    print(len(productos))

                 case "b":
                    nuevo = input("Introduce el nuevo producto: ")
                    productos.append(nuevo)
                 
                 case "c":
                    suma = 0
                    for i, producto in enumerate(productos):
                       print(i, producto)

                    i = int(input("Introduce el indice del producto que quieres cambiar: "))
                    nuevo = input("Introduce el nuevo producto: ")
                    productos[i] = nuevo

                 case "d":
                    for i, producto in enumerate(productos):
                       print(i, producto)
                    i = int(input("indice que se quiere eliminar: "))
                    print(f"{productos[i]} eliminado")
                    del productos[i]
           
           case 2:
              for i, info in enumerate(info_tienda):
                 print(i, info)
              print("La longuitud de la tupla es: ", len(info_tienda))

              i = int(input("Que indice quieres ver?: "))
              print("En este indice tenemos: ", info_tienda[i])

           case 3:
              print
           case 4:
              break
           case _:
                print("opcion no valida")

    except ValueError: 
       print("Error: Valor invalido")
    except IndexError:
       print("Error: caracter no esperado")

