#Escopo: crie uma variável com let dentro de if (true) { ... } e investigue o que acontece ao acessá-la fora do bloco.

if True:
    mensagem = "Criada dentro do if"

print(mensagem)  # Funciona normalmente. Saída: Criada dentro do if


"""Aqui eu entendi que o exercício deve se tratar de uma particulariedade do java script

Fui pesquisar e tive a seguinte resposta

Conclusão: Sua leitura está certa — essa é uma particularidade do JavaScript, e o Python funciona exatamente ao contrário. No Python, blocos como if não criam um escopo isolado: uma variável criada dentro de um if True: continua existindo e pode ser acessada normalmente fora dele.

A diferença entre as duas linguagens
No JavaScript (let): Chaves { } criam um escopo de bloco. Uma variável criada com let dentro de um if morre assim que a chave fecha; tentar acessá-la fora gera um ReferenceError. (Esse exercício existe no JS para mostrar a diferença entre o let moderno e o antigo var, que vazava para fora do bloco).

No Python: A indentação organiza o fluxo do código, mas não isola variáveis. Em Python, apenas funções (def), classes e módulos (arquivos) criam um escopo fechado. Qualquer variável criada dentro de if, for ou while continua visível no restante daquele mesmo nível."""