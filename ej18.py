productos = ["manzana", "platanos", "naranjas", "kiwi", "fresas"]
info_tienda = ["Fruteria de la Huerta", "Calle Mayor 12", "912345678", "2010"]
precios = {"manzanas": 1.50, "platanos": 2.10, "naranjas": 1.20, "kiwis":3.45, "fresas": 2.80}

while True:

    print("\n --- Menu Fruteria de la Huerta ---")
    print("1. Gestion de listas")
    print("2. Consulta de tupla")
    print("3. Gestion de diccionario")
    print("4. Salir del programa")

    try:
        opcion = int(input("\n Introduce la opcion aqui: "))

        match opcion:
            case 1: 
                print("\n a) Consultar\n b) Añadir\n c) Modificar\n d) Eliminar" )

                sub = input("\n Introduce una opcion:").lower()

                match sub:
                    case "a":
                        print(f"Productos : {productos}")
                    case "b":
                        nuevo = input("Introduce el nombre del nuevo producto: ")
                        productos.append(nuevo)
                        print(f"{nuevo} añadido correctamente")
                    case "c":
                        for i, p in enumerate(productos):
                            print(f"{i}: {p}")
                        indice = int(input("introduce el indice a modificar: "))
                        nuevo = input("Nuevo nombre del producto: ")
                        productos[indice] = nuevo
                        print("Producto modificado")
                    case "d":
                        for i, p in enumerate(productos):
                            print(f"{i}: {p}")
                        indice = int(input("Introduce el indice que quieres eliminar: "))
                        productos.remove(productos[indice])
            case 2:
                print(info_tienda)
                print("Longuitud de la tupla: ", len(info_tienda))
                print(info_tienda[0])
                print(info_tienda[1])
                print(info_tienda[2])
                print(info_tienda[3])
            case 3:
                print ("\n a) Catalogo completo \n b) Buscar concreta \n c) añadir o actualizar producto \n d)Eliminar fruta")

                sub = input("Introduce una opcion: ").lower()

                match sub:
                    case "a":
                        for f, p in precios.items():
                            print(f"Productos: {f}, Precios: {p}")
                    case "b":
                        busqueda = input("Que fruta buscas?: ")
                        print(precios[busqueda])
                    case "c":
                        opcion = input("Que vas a hacer? Añadir o Actualizar").lower
                        if opcion == "añadir":
                            nuevo = input("Introduce el nombre de la nueva fruta:")
                            precio[fruta]=nuevo
                        elif opcion == "actualizar":
                            print("hola")
                    case "d":
                        nombre = input("Que fruta quieres eliminar?: ")
                        if nombre in precios:
                            precios.remove(nombre)
                        else: 
                            print("no existe")

            case 4:
                print("Saliendo del programa...")
                break
            case _:
                print("Opcion no valida.")

    except ValueError:
        print("Error. Introduce un valor valido")
    except IndexError:
        print("Error. Ese indice no existe en la lista")