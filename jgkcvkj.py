while True:
    print("=== MI PRIMER MENÜ ===")
    print("1. SUMA")
    print("2. RESTA")
    print("3. Hola")
    print("4. Adios")

    opcion = int(input("Seleccione una opción: "))

    if opcion ==1:
        print("Sumando")
    elif opcion ==2:
        print("Restando")
    elif opcion == 3:
        print("Saludando")
    elif opcion == 4:
        print("Saliendo")
        break

