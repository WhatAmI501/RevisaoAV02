def imposto(valor):
    resultado = valor * 0.15
    return resultado + valor

valor = float(input("Digite um valor: "))
valorFinal = imposto(valor)
print(valorFinal)