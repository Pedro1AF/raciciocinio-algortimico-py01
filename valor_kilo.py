import pandas as pd
#algortimo para medir preço por kg dos produtos
print("Bem vindo ao preço por kilo, vamos começar adicionando os produtos!\n")
#arrays de armazenamento das infos dos produtos
preco_produtos = [ ]
nome_produtos = [ ]

#laço de repetição para adiconar preço e nome de cada produto e escolhendo continuar ou não
while True:
    adicionar_preco = input("Adicione o valor em R$ da Kg do produto: ")
    adcionar_nome = input("Adicione o nome deste produto: ")
    formatacao = "R$" + adicionar_preco 
    inserir_preco = preco_produtos.append(formatacao)
    inserir_nome = nome_produtos.append(adcionar_nome)
    comando = input("Deseja adiconar mais produtos? (y/n)").lower()
    if comando == 'n':
        break  
    else:
        print("Adicionar mais um produto!")
        
#tabela do pandas com os produtos e os preços
df = pd.DataFrame({
    'Nome': nome_produtos,
    'preco da kg': preco_produtos
})

print(df)

#olha na verdade poderia ser bem mais simples o codigo mas me empolguei em printar bonitinho
#esse foram os exercicios, espero que tenha deixado bem documentado cada codigo