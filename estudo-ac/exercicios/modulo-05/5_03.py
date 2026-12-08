#Menu: utilize switch com "cafe", "suco" e "sanduiche" para exibir o preço de cada item.

"""
Esse comando não existe no python, então fui procurar a solução e entender o porque. Ainda não vi strip e nem match item, mas fica arquivada a solução.

Conclusão: Em Python não existe a palavra-chave switch. O equivalente direto (disponível desde o Python 3.10) é a estrutura match / case, onde o default do JavaScript é substituído por case _: e não se usa break.Solução com match / case (equivalente ao switch)Python# 1. Menu: utilize switch com "cafe", "suco" e "sanduiche" para exibir o preço de cada item.

item = input("Digite o item (cafe, suco ou sanduiche): ").strip().lower()

match item:
    case "cafe":
        print("Café: R$ 5.00")
    case "suco":
        print("Suco: R$ 8.50")
    case "sanduiche":
        print("Sanduíche: R$ 12.00")
    case _:
        print("Item inválido.")
Pontos cegos na migração JS $\rightarrow$ PythonNunca coloque break dentro do case:No JavaScript, você precisa do break para impedir que a execução invada o case de baixo (fall-through). No Python, cada case já encerra sozinho. Se você escrever break ali dentro, vai tomar um SyntaxError (ou encerrar um loop inteiro por acidente, caso o match esteja dentro de um for/while).case _: é o default:O sublinhado (_) funciona como coringa e captura qualquer valor que não tenha correspondido às opções anteriores.Como agrupar casos (OR):No JS você empilha case "cafe": case "expresso":. No Python, você separa as opções na mesma linha com uma barra vertical (|): case "cafe" | "expresso":.Como isso é feito na prática em Python (Dicionário)Para o exercício, use o match / case acima. Porém, no dia a dia em Python, mapear nomes fixos para valores (como um cardápio ou tabela de preços) raramente usa match ou if/elif: usa-se um dicionário (dict), que separa os dados da lógica e evita repetir print:Pythonmenu = {
    "cafe": 5.00,
    "suco": 8.50,
    "sanduiche": 12.00,
}

item = input("Digite o item (cafe, suco ou sanduiche): ").strip().lower()
preco = menu.get(item)

if preco is not None:
    print(f"Preço: R$ {preco:.2f}")
else:
    print("Item inválido.")
    
    """