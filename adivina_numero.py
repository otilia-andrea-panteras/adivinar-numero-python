import random

def adivinar_numero():
    numero_secreto = random.randint(1, 20)
    intentos = 0
    print("¡Bienvenido! He pensado un número del 1 al 20.")

    while True:
        try:
            intento = int(input("Adivina el número: "))
            intentos += 1
            
            if intento < numero_secreto:
                print("Más alto...")
            elif intento > numero_secreto:
                print("Más bajo...")
            else:
                print(f"¡Correcto! Lo adivinaste en {intentos} intentos.")
                break
        except ValueError:
            print("Por favor, ingresa un número válido.")

if __name__ == "__main__":
    adivinar_numero()   