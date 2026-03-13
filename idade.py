#algoritmo para medir idade do usuário com base em seu ano de nascimento
def idade_usuario(ano_nascimento, ano_presente):
    #realizar conta de subtração entre ano e nascimento
    calculo_idade = ano_presente - ano_nascimento
    return calculo_idade

#inputs de entrada do usuario 
nascimento_usuario = int(input("Insira seu ano de nascimento: "))
ano_atual = int(input("Insira o ano atual: "))
#retorno da idade do usuario no ano atual
idade = idade_usuario(nascimento_usuario, ano_atual)

#output dessas informaçoes
print(f"Sua idade no ano de {ano_atual} é de {idade} anos.")