valor = float(input("Digite um valor: "))
valor2 = float(input("Digite outro valor: "))
try: 
    print(valor / valor2)
except ZeroDivisionError:
    print("ERRO: Digite um valor válido!")
