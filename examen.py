# 1. Informacion inicial

EMPRESA_INFO = ("Tech Solutions S.L.", "B-12345678", "Madrid")
departamentos = [ ["Informatica", 12], ["Recursos Humanos", 4] ]
inventario_dict = { "Electronica": [["Televisor", 450.0], ["Movil", 300.0]], "Hogar": [["Microondas", 120.0]] }

#2. Menu de opciones

while True:
    
    print("===GESTION INTERNA - Tech Solutions S.L ===")
    print("1. Añadir nuevo departamento")
    print("2. Imprimir: departamentos, numeros de personas y el numero total de empleados de la empresa")
    print("3. Imprimir: inventario de productos y el nombre del producto con un precio mayor")
    print("4. Salir")

    try:
        
        opcion = int(input("Elige una opcion(1-4): "))

        match opcion:
            case 1:
                nombre = input("Introduce el nombre del departamento: ")
                numero = input("Introduce el numero de trabajadores: ")
                departamentos.append([nombre, numero])
            case 2:
                total = 0
                for dep, num in departamentos:
                    print(f"Departamento: {dep} - Numero de personas: {num}")
                    total += num
                print("TOTAL DE EMPLEADOS EN LA EMPRESA: ", total)
            case 3:
                print("--- INVENTARIO POR DEPARTAMENTO ---")
                for dep in inventario_dict:
                    print(f"Departamento: {dep}")
                    for producto, precio in departamentos:
                        print(f"Producto: {producto} - Precio: {precio}")
            case 4:
                break
            case _:
                print("Opcion no valida")

    except ValueError:
        print("Error: El valor no es valido.")


