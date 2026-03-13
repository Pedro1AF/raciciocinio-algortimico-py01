#algoritimo conversor de celcius para fahrenheit
def conversor_temperatura(celcius):
    primeiro_calculo =  celcius * 9/5
    segundo_calculo = primeiro_calculo + 32
    return segundo_calculo

#abaixo input que puxa o valor em celcius
temp_celcius = int(input("Insira a temperatura para conversão:  "))
#valor esse que é enviado para nossa função de calculo
temp_fahren = conversor_temperatura(temp_celcius)

#e que por final é printado no output a temperatura em celcius e em fahrenheit
print(f"a temperatura em celcius é de {temp_celcius}°C e convertido para fahrenheit: {temp_fahren}°F")