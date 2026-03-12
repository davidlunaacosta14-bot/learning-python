print("Bienvenidos a la calculadora")
print("Para salir escribe Salir")
print("Las operaciones son Suma, Resta, Multiplicacion, division")

resultado = ""
while True:
    if not resultado:  # esto seria, si no hay resultado
        resultado = input("ingrese numero: ")
        if resultado.lower() == "salir":
            break
        resultado = int(resultado)
    op = input("ingresa operacion: ")
    if op.lower() == "salir":
        break
    n2 = input("ingresa siguente numero: ")
    if n2.lower() == "salir":
        break
    n2 = int(n2)

    if op.lower() == "suma":
        resultado += n2
    elif op.lower() == "resta":
        resultado -= n2
    elif op.lower() == "multiplicacion":
        resultado *= n2
    elif op.lower() == "division":
        resultado /= n2
    else:
        print("operacion no valida")
        break
    # esto se repite por que esta en  el ciclo while todo el texto
    print(f"el resultado es {resultado}")
