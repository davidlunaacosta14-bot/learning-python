# numero = 1
# while numero < 100:
#     print(numero)
#     numero *= 2 o numero = numero * 2
# el tope es el 100, el ciclo while para hasta que sea falso

# comando = ""
# while comando.lower() != "salir":        ! este signo significa distinto , lo de comando.lower() es para poner todas en minusculas lo cual hace que lo lea en minusculas
#     comando = input("$ ")    el signo de dolar es para los comandos pero no importa si lleva o no
#     print(comando)

while True:
    comando = input("$ ")
    print(comando)
    if comando.lower() == "salir":  # en est6e caso este seria como el falso
        break
