import random
import datetime as dt

def decora(funcion):
    def wrapp():
        print("Antes de adivinación")
        funcion()
        print("Después de adivinación")
    return wrapp


def num_enc():
    numero = int(random.randint(0, 50))
    return numero

def num_ped():
    try:
        numero = int(input("ingresa un numero: "))
        if type(numero) != int:
            raise ValueError("Ingrese un numero valido")
        while(numero < 0 or numero > 50):
            print("ingresa un número entre 0 y 50")
            numero = int(input("ingresa un numero: "))
        return numero
    except ValueError as e:
        print(e)

@decora
def adivina():
    numero = num_enc()
    prueba = num_ped()
    while numero != prueba:
        if numero > prueba:
            print("El número es mayor")
            prueba = num_ped()
        elif numero < prueba:
            print("El número es menor")
            prueba = num_ped()
    print(f"Felicitaciones, el número era {prueba}, has ganado")
    print(f"fecha del logro: {dt.datetime.now().day}/{dt.datetime.now().month} a las {dt.datetime.now().hour}:{dt.datetime.now().minute}\n")
