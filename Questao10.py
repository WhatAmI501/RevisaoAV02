def dividir(a,b):
    try:
        a / b
    except ZeroDivisionError:
        return "ERRO!"
    return a / b

valor = int(input("Digite um valor: "))
valor2 = int(input("Digite outro valor: "))
valorDividido = dividir(valor, valor2)
print(valorDividido)

    