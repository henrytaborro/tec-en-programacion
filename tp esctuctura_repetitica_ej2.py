usuario_correcto= "alumno"
clave_correcta= "python123"
intentos = 0

while intentos <3:
    usuario =input("Ingrese su usuario:  ").strip()
    clave = input( "ingrese su clave:  ").strip()

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido")
        break
    else :
        print("Datos incorectos")
        intentos += 1
if intentos ==3:
    print("Cuenta bloqueada")
if intentos <3:
    opcion =""

    while opcion != "4":
        print("/MENU/")
        print("1. Estado de la inscripcion")
        print("2. Cambio de clave")
        print("1. Mostrar mensaje motivacional")
        print("1. Salir")

        opcion = input("Ingrece una opcion:  ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
            print(" Opcion Invalidad")
            opcion = input("Ingrece una opcion valida:  ")
        if opcion == "1":
            print("Inscripto")

        elif opcion == "2":
            nueva_clave= input("Ingrese una nueva clave:  ")
            confirmar_clave =input("Confirma nueva clave: ")

            if len(nueva_clave) < 6:
                print("Error: la clave debe tener minimo 6 caracteres")
            elif nueva_clave != confirmar_clave:
                print("Las claves no coinciden")
            else:
                clave_correcta == confirmar_clave
                print("Clave cambiada correctamente")
        elif opcion == "3":
            print(" Sigue adelnate , vas muy bien ")

        elif opcion =="4":
            print("Salindo del sitema...")
            

             


