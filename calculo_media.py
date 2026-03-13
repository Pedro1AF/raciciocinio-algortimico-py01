#algoritmo que calcula a média de quantas notas desejar inserir (nao coloquei só 4 pra deixar + completo    )
def calculo_media(notas):
    quantidade_notas = len(notas)
    soma_notas = sum(notas)
    media_total_notas = soma_notas / quantidade_notas
    return media_total_notas

#este é o array aonde as notas vão ser armazenadas
lista_notas = [ ]
#aqui é de onde se define o numero de notas que vao ser calculadas
numero_notas = int(input("Inisira aqui o numero de notas que você deseja calcular a média: "))

#e aqui é um laço que se repete com base no numero de notas que foi inserido acima 
for i in range(numero_notas):
    usuario_nota = int(input("Insira aqui suas notas: "))
    #esses dois um captura o valor das notas e outro envia esses valores capturados para dentro do array
    lista_notas.append(usuario_nota)

media_notas = calculo_media(lista_notas)
#por ultimo esses dois, um puxa o valor retornado por nossa função e o outro printa isto no output
print(media_notas)




