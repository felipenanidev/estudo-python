#Escreva uma função que receba o lado de um quadrado e retorne sua área (A = lado²)

def areaQuadrado(a):
    return a * a 

num1 = int(input("Digite o valor lado do quadrado: "))

resultado = areaQuadrado(num1)

print(f"A área desse quadrado é de {resultado}m²")


## ou

def area_quadrado(lado):
    return lado ** 2

lado = float(input("Digite o valor do lado do quadrado: "))
resultado = area_quadrado(lado)

print(f"A área desse quadrado é de {resultado}m²")