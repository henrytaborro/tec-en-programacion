
# ARENA DEL GLADIADOR

while True:
    nombre = input("Ingrese nombre del gladiador: ")
    if nombre.isalpha():
        break
    else:
        print("Error: Solo se permiten letras")


vida_jugador = 100
vida_enemigo = 100
pociones = 3
turno_jugador = True
juego_activo = True


def pedir_opcion():
    while True:
        op = input("1-Atacar | 2-Poción: ")
        if op.isdigit() and (op == "1" or op == "2"):
            return int(op)
        else:
            print("Opción inválida")


# JUEGO


print(f"\nBienvenido {nombre} a la arena ⚔️")

while juego_activo:

    print("\n----------------------")
    print(f"Tu vida: {vida_jugador}")
    print(f"Vida enemigo: {vida_enemigo}")
    print(f"Pociones: {pociones}")
    print("----------------------")

    if turno_jugador:
        print("\nTu turno")
        opcion = pedir_opcion()
        if opcion == 1:
            daño = 10

            critico = input("¿Golpe crítico? (s/n): ").lower()
            if critico == "s":
                daño = int(daño * 1.5)

            vida_enemigo -= daño
            print(f"Atacaste e hiciste {daño} de daño")

        elif opcion == 2:
            if pociones > 0:
                vida_jugador += 20
                if vida_jugador > 100:
                    vida_jugador = 100
                pociones -= 1
                print("Usaste una poción (+20 vida)")
            else:
                print("No tenés pociones")

        turno_jugador = False

    # TURNO ENEMIGO
   
    else:
        print("\nTurno del enemigo")

        daño = 12
        vida_jugador -= daño
        print(f"El enemigo te hizo {daño} de daño")

        turno_jugador = True

    # FIN DEL JUEGO

    if vida_jugador <= 0:
        print("\n💀 PERDISTE")
        juego_activo = False

    elif vida_enemigo <= 0:
        print("\n GANASTE")
        juego_activo = False