#Escreva uma função que receba a base e a altura de um triângulo e retorne sua área

def areaTriangulo(base,altura):
    return (base*altura)/2

num1 = int(input("Digite o valor da base do triângulo: "))
num2 = int(input("Digite o valor da altura do triângulo: "))

resultado = areaTriangulo(num1, num2)

print(f"A área desse quadrado é de {resultado}m²")

