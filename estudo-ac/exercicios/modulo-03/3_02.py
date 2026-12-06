eh_professor = True
tem_passe_especial = True
print(eh_professor or tem_passe_especial)

# 2. É professor, mas não tem passe especial
eh_professor = True
tem_passe_especial = False
print(eh_professor or tem_passe_especial)

# 3. Não é professor, mas tem passe especial
eh_professor = False
tem_passe_especial = True
print(eh_professor or tem_passe_especial)

# 4. Não é professor e não tem passe especial
eh_professor = False
tem_passe_especial = False
print(eh_professor or tem_passe_especial)