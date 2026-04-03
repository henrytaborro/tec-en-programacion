#turnos
# Turnos del lunes
lunes1 = " "
lunes2 = " "
lunes3 = " "
lunes4 = " "

# Turnos del martes
martes1 = " "
martes2 = " "
martes3 = " "

# 1. Pedir nombre del operador (solo letras)
operador = input("Ingrese nombre del operador: ")

while not operador.isalpha():
    print("Error. Debe ingresar solo letras.")
    operador = input("Ingrese nombre del operador: ")

print("Bienvenido/a,", operador)

opcion = "0"

# 2. Menú repetitivo hasta salir
while opcion != "5":
    print("\n--- MENU ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del dia")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Elija una opcion: ")

    while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4" and opcion != "5"):
        print("Error. Opcion invalida.")
        opcion = input("Elija una opcion: ")

    # 3. Reservar turno
    if opcion == "1":
        dia = input("Elegir dia (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Error. Dia invalido.")
            dia = input("Elegir dia (1=Lunes, 2=Martes): ")

        nombre = input("Ingrese nombre del paciente: ")

        while not nombre.isalpha():
            print("Error. Debe ingresar solo letras.")
            nombre = input("Ingrese nombre del paciente: ")

        if dia == "1":
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Ese paciente ya tiene turno en Lunes.")
            else:
                if lunes1 == " ":
                    lunes1 = nombre
                    print("Turno reservado en Lunes - Turno 1")
                elif lunes2 == " ":
                    lunes2 = nombre
                    print("Turno reservado en Lunes - Turno 2")
                elif lunes3 == " ":
                    lunes3 = nombre
                    print("Turno reservado en Lunes - Turno 3")
                elif lunes4 == " ":
                    lunes4 = nombre
                    print("Turno reservado en Lunes - Turno 4")
                else:
                    print("No hay lugares disponibles en Lunes.")

        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Ese paciente ya tiene turno en Martes.")
            else:
                if martes1 == " ":
                    martes1 = nombre
                    print("Turno reservado en Martes - Turno 1")
                elif martes2 == " ":
                    martes2 = nombre
                    print("Turno reservado en Martes - Turno 2")
                elif martes3 == " ":
                    martes3 = nombre
                    print("Turno reservado en Martes - Turno 3")
                else:
                    print("No hay lugares disponibles en Martes.")

    # 4. Cancelar turno
    elif opcion == "2":
        dia = input("Elegir dia (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Error. Dia invalido.")
            dia = input("Elegir dia (1=Lunes, 2=Martes): ")

        nombre = input("Ingrese nombre del paciente: ")

        while not nombre.isalpha():
            print("Error. Debe ingresar solo letras.")
            nombre = input("Ingrese nombre del paciente: ")

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = " "
                print("Turno cancelado en Lunes - Turno 1")
            elif lunes2 == nombre:
                lunes2 = " "
                print("Turno cancelado en Lunes - Turno 2")
            elif lunes3 == nombre:
                lunes3 = " "
                print("Turno cancelado en Lunes - Turno 3")
            elif lunes4 == nombre:
                lunes4 = " "
                print("Turno cancelado en Lunes - Turno 4")
            else:
                print("Ese paciente no tiene turno en Lunes.")

        else:
            if martes1 == nombre:
                martes1 = " "
                print("Turno cancelado en Martes - Turno 1")
            elif martes2 == nombre:
                martes2 = " "
                print("Turno cancelado en Martes - Turno 2")
            elif martes3 == nombre:
                martes3 = " "
                print("Turno cancelado en Martes - Turno 3")
            else:
                print("Ese paciente no tiene turno en Martes.")

    # 5. Ver agenda del día
    elif opcion == "3":
        dia = input("Elegir dia (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Error. Dia invalido.")
            dia = input("Elegir dia (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\nAgenda del Lunes")

            if lunes1 == " ":
                print("Turno 1: Libre")
            else:
                print("Turno 1:", lunes1)

            if lunes2 == " ":
                print("Turno 2: Libre")
            else:
                print("Turno 2:", lunes2)

            if lunes3 == " ":
                print("Turno 3: Libre")
            else:
                print("Turno 3:", lunes3)

            if lunes4 == " ":
                print("Turno 4: Libre")
            else:
                print("Turno 4:", lunes4)

        else:
            print("\nAgenda del Martes")

            if martes1 == " ":
                print("Turno 1: Libre")
            else:
                print("Turno 1:", martes1)

            if martes2 == " ":
                print("Turno 2: Libre")
            else:
                print("Turno 2:", martes2)

            if martes3 == " ":
                print("Turno 3: Libre")
            else:
                print("Turno 3:", martes3)

    # 6. Resumen general
    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != " ":
            ocupados_lunes = ocupados_lunes + 1
        if lunes2 != " ":
            ocupados_lunes = ocupados_lunes + 1
        if lunes3 != " ":
            ocupados_lunes = ocupados_lunes + 1
        if lunes4 != " ":
            ocupados_lunes = ocupados_lunes + 1

        if martes1 != " ":
            ocupados_martes = ocupados_martes + 1
        if martes2 != " ":
            ocupados_martes = ocupados_martes + 1
        if martes3 != " ":
            ocupados_martes = ocupados_martes + 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("\nResumen general")
        print("Lunes -> Ocupados:", ocupados_lunes, "- Disponibles:", disponibles_lunes)
        print("Martes -> Ocupados:", ocupados_martes, "- Disponibles:", disponibles_martes)

        if ocupados_lunes > ocupados_martes:
            print("Dia con mas turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Dia con mas turnos: Martes")
        else:
            print("Dia con mas turnos: Empate entre Lunes y Martes")

    # 7. Cerrar sistema
    elif opcion == "5":
        print("Sistema cerrado.")