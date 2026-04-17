import string
import random

while True:
    longitud = int(input("Ingresar el tamaño de la password: "))

    caracteres = string.ascii_letters + string.digits + string.punctuation

    contrasena = "".join(random.choice(caracteres) for i in range(longitud))

    print("Password generada:", contrasena)

    continuar = input("¿Querés generar otra? (s/n): ").lower()

    if continuar != "s":
        print("Programa finalizado, recuerda guardar tu nueva password segura.")
        break