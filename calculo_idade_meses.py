#algoritimo que calcula sua idade em meses
def ano_meses(idade):
    calculo = idade * 12
    return calculo
#input que pede sua idade
idade = int(input("Insira aqui sua idade: "))
#var que envia essa idade para dentro do array e recebe o calculo dos meses
idade_meses = ano_meses(idade)
#print no output da idade em meses
print(idade_meses)