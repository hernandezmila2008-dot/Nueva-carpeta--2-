print("Hello")
#Este programa te mostrará tres opciones de las cuales son nombres,operaciones o si prefieres salir

opcion = 0

while opcion != 3:
    print("MENU PRINCIPAL")
    print("1. Nombres")
    print("2. Operaciones")
    print("3. Salir")

    op = input("Seleccione una opción: ")

    if op == "1" or op == "2" or op == "3":
        opcion = int(op)
    else:
        print("No que te pasa")
        continue

    if opcion == 1:
        sub = 0
        while sub != 3:
            print("SUBMENU NOMBRES")
            print("1. Saludar")
            print("2. Mostrar inicial")
            print("3. Volver")

            op2 = input("Selecciona una opción: ")

            if op2 == "1" or op2 == "2" or op2 == "3":
                sub = int(op2)
            else:
                print("Esta mal onichan")
                continue

            if sub == 1:
                nom = input("Ingresa tu nombre: ")

                tiene_numero = 0
                for let in nom:
                    if let >= "0" and let <= "9":
                        tiene_numero = 1

                if tiene_numero == 1:
                    print("Que te pasa onichan: no números")
                else:
                    print("Holii", nom)

            elif sub == 2:
                nom = input("Ingresa tu nombre: ")

                tiene_numero = 0
                for letra in nom:
                    if letra >= "0" and letra <= "9":
                        tiene_numero = 1

                if tiene_numero == 1:
                    print("No onichan: no números")
                else:
                    print("Inicial:", nom[0])

    elif opcion == 2:
        sub = 0
        while sub != 3:
            print("SUBMENU OPERACIONES")
            print("1. Sumar")
            print("2. Multiplicar")
            print("3. Volver")

            op3 = input("Selecciona una opción: ")

            if op3 == "1" or op3 == "2" or op3 == "3":
                sub = int(op3)
            else:
                print("Eso no onichan")
                continue

            if sub == 1:
                a = input("Numero 1: ")
                b = input("Numero 2: ")

                valido = 1

                for letra in a:
                    if letra < "0" or letra > "9":
                        valido = 0

                for letra in b:
                    if letra < "0" or letra > "9":
                        valido = 0

                if valido == 1:
                    print("Resultado:", int(a) + int(b))
                else:
                    print("Esta mal onichan")

            elif sub == 2:
                a = input("Numero 1: ")
                b = input("Numero 2: ")

                valido = 1

                for letra in a:
                    if letra < "0" or letra > "9":
                        valido = 0

                for letra in b:
                    if letra < "0" or letra > "9":
                        valido = 0

                if valido == 1:
                    print("Resultado:", int(a) * int(b))
                else:
                    print("No eso esta mal onichan")

    elif opcion == 3:
        print("Saliendo...")