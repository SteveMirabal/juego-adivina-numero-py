import random

def juego_adivinanza():
    numero_secreto = random.randint(1, 100)
    intentos = 0
    adivinado = False

    print("¡Bienvenido al juego de adivinanza de números!")
    print("Estoy pensando en un número entre 1 y 100.")
    print("Itenta adivinarlo")

    while not adivinado:

        adivinanza = input("Introduce un numero del 1 al 100: ")

        if adivinanza.isdigit():
            adivinanza = int(adivinanza)
            intentos += 1

            if adivinanza < numero_secreto:
                print(f"Demasiado bajo. Intenta de nuevo. numero {adivinanza}")
            elif adivinanza > numero_secreto:
                print(f"Demasiado alto. Intenta de nuevo. numero {adivinanza}")
            else:
                adivinado = True
                print(f"¡Felicidades! Has adivinado el número {numero_secreto} en {intentos} intentos.")
        else:
            print("Por favor, introduce un número válido del 1 al 100.")

juego_adivinanza()
# Fin del juego