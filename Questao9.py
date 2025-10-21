try:
    valor = int(input("Digite um número: "))
    valor2 = int(input("Digite outro número: "))

except ValueError:
    print("ERRO: Digite um valor!")
    exit()

try:
    print(valor/valor2)
    
except ZeroDivisionError:
    print("ERRO: A divisão não pode ser por 0!")
