nombre = input("Nombre: ").strip()
while nombre == " " or not nombre.isalpha():
    print("Error: Ingrese un nombre valido sin numeros y solo letras")
    nombre = input("Nombre: ").strip()

cantidad_str = input("Ingrese la cantidad de productos :  ").strip()

while not cantidad_str.isdigit() or int(cantidad_str) == 0:
    print("Error: ingresa un numero entero positvo")
    cantidad_str = input("Ingrese la cantidad de productos :  ").strip()

cantidad_int = int(cantidad_str)
total_sin_descuento= 0
total_con_descuento= 0.0


for i in range(1,cantidad_int+1):
    precio_str = input(f"Productos {i} - precio: ").strip()

    while not precio_str.isdigit() or int(precio_str) == 0:
     print("Error: debe ingresar un numero entero positivo")
     precio_str = input(f"Productos {i} - precio: ").strip()
     
    precio_int = int(precio_str)
    
    desc = input("¿Tiene descuento? S/N :   ").strip().lower()

    while desc != "s" and desc != "n":
       print("Error: por facolo coleque S para si y N para no")
       desc = input("¿Tiene descuento? S/N :   ").strip().lower()
    
    total_sin_descuento += precio_int
    if desc =="s":
       precio_final= precio_int*0.9
    else:
       precio_final=precio_int

    total_con_descuento +=precio_final

ahorro = total_sin_descuento - total_con_descuento   
promedio= total_con_descuento/cantidad_int

print()
print(f"Total sin descuento: $ {total_sin_descuento:.2f}")
print(f"Total con descuento: $ {total_con_descuento:.2f}")
print(f"Ahorro Total: $ {ahorro:.2f}")
print(f"Promedio por prducto: $ {promedio:.2f}")