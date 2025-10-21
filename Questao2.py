def calcular_desconto(numero):
    desconto = numero * 0.9 
    return desconto

valor = float(input("Digite o valor desejado: "))
valorDescontado = calcular_desconto(valor)

print(f"R$ {valor} com desconto de 10% fica R$ {valorDescontado}.")

