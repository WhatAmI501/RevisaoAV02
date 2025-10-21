def calcular_imc(peso, altura):
    resultado = peso / (altura**2)
    return resultado

def classe_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 24.9:
        return "Peso normal"
    else:
        return "Acima do peso"
    
peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura em metros: "))

calculoFinal = calcular_imc(peso, altura)
classe = classe_imc(calculoFinal)

print(f"{calculoFinal:2f}")
print(classe)