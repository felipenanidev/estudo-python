#Fixação adicional: Classifique notas: >=7 aprovado, >=5 recuperação, demais reprovado; rejeite fora de 0 a 10.

notaAluno = float(input("Digite a nota do aluno: "))

if not (0 <= notaAluno <= 10):
    print("Nota inválida. Digite um valor entre 0 e 10.")
elif notaAluno >= 7:
    print("Aluno(a) aprovado(a)!")
elif notaAluno >= 5:
    print("Aluno(a) está de recuperação")
else:
    print("Aluno(a) reprovado(a)")