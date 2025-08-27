import random

print("🎮 Bienvenido al juego: Adivina el número 🎮")

numero_secreto = random.randint(1, 20)
intentos = 0

while True:
    intento = int(input("Adivina un número entre 1 y 20: "))
    intentos += 1

    if intento == numero_secreto:
        print(f"¡Felicidades! Adivinaste en {intentos} intentos.")
        break
    elif intento < numero_secreto:
        print("El número es más grande.")
    else:
        print("El número es más pequeño.")
