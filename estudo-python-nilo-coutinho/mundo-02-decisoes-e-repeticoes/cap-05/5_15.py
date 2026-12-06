# Máquina registradora: leia o código do produto (1 = R$ 0,50; 2 = R$ 1,00; 3 = R$ 4,00; 5 = R$ 7,00;
# 9 = R$ 8,00) e a quantidade, repetindo até digitar 0, e imprima o total da compra. Códigos inválidos
# devem ser avisados.
print("Bem vindo(a) a máquina registradora")

total = 0

while True:
    codigo = int(input("Digite o código do produto (0 para encerrar): "))

    if codigo == 0:
        break

    if codigo == 1:
        preco = 0.50
    elif codigo == 2:
        preco = 1.00
    elif codigo == 3:
        preco = 4.00
    elif codigo == 5:
        preco = 7.00
    elif codigo == 9:
        preco = 8.00
    else:
        print("Código inválido")
        continue

    quantidade = int(input("Digite a quantidade: "))
    total = total + preco * quantidade

print(f"O total das compras é de R${total:.2f}")
    
    
