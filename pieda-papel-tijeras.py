# DESAFÍO
# Que lo ingresado por el usuario sea lowerCase de tal forma de comparar minúscula con minúscula
# más de 1 turno con el bucle While (al mejor de tres)

nombre1 = input("¿Cómo se llamar el jugador 1? ")
nombre2 = input("¿Cómo se llamar el jugador 2? ")

jugador1 = input("Hola " + nombre1 + " ¿Que eliges? ¿Piedra, Papel o Tijeras?: ")
jugador2 = input("Hola " + nombre2 + " ¿Que eliges? ¿Piedra, Papel o Tijeras?: ")

condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
condicion2 = jugador1 == "papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

if jugador1 == jugador2:
    print("Ha sido un empate")
elif condicion1 or condicion2 or condicion3:
    print("Ha ganado: ", nombre1)
else:
    print("Ha ganado: ", nombre2)