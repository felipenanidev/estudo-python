#Fixação adicional: Verifique se idade 18 está no intervalo inclusivo de 18 a 65.

idade = int(input("Digite a idade: "))

if 18 <= idade <= 65:
    print("A idade está dentro do intervalo inclusivo")
else:
    print("A idade não está dentro do intervalo inclusivo")