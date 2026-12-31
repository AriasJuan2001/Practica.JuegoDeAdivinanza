import random
numero_secreto = random.randint(0,10)
print("Adivina el numero entre el 0 y el 10 inclusive")

def ValidacionDeNum(a):
    while True:
        try:  
            a = int(a)
            return a
        except ValueError:
            a = input("Caracteres invalidos, intenta de nuevo: ")   

def ValidacionDeRango(a):
    a = ValidacionDeNum(a)
    while a > 10 or a < 0:
        a = input("Valor fuera de rango, elije otro numero: ")
        a = ValidacionDeNum(a)
    return a

intentos = 0
adivinado = False

while adivinado == False:
    num = input("Ingresa el numero: ")
    num = ValidacionDeNum(num)
    num = ValidacionDeRango(num)
    intentos += 1
    while num != numero_secreto:
        num = input("Incorrecto, ingresa otro numero: ")
        num = ValidacionDeNum(num)
        num = ValidacionDeRango(num)
        intentos += 1
    adivinado = True

print("Adivinaste el numero el cual era el", numero_secreto, "Despues de intentarlo:", intentos, "veces.")
