#algortimo para medir o valor que um cliente deve pagar para a locadora de carros
def valor_locador(valor, dias_locados):
    quantia_pagar = valor * dias_locados
    return quantia_pagar

#aqui esta definido o valor diario de locação
valor_dia = 100
#input que pergunta os dias de uso do carro
dias_uso = int(input("quantos dias o cliente alocou este carro: "))
#e que por este valor_total sao enviados para nossa função de calculo
valor_total = valor_locador(valor_dia, dias_uso)

#print do valor total da locação
print(valor_total)