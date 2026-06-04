a = int(input('Bem vindo ao Simulador de Investimentos! Como deseja realizar sua simulação? \nOpção 1 - Quanto terei no futuro? \nOpção 2 - Quanto tempo preciso investir? \nEscolha uma das opções através do número: '))
if a == 1:

    val_inicial = float(input('Digite aqui o valor inicial: '))
    apor_mensal = float(input('Digite aqui o valor de aporte mensal: '))
    rentabilidade = float(input('Digite aqui a rentabilidade esperada ao ano (recomendado 8 a 10 %): '))
    tempo = int(input('Digite aqui por quanto anos deseja investir: '))

    saldo = val_inicial
    tempo_meses = tempo * 12
    rentabilidade_mes = ((1 + (rentabilidade/100))**(1/12) - 1)

    contador_meses = 0

    while contador_meses < tempo_meses:
            saldo *= (1 + rentabilidade_mes)
            saldo += apor_mensal
            contador_meses += 1
    
    print(f'Você terá no final de {tempo} anos o valor de  R$ {saldo:.2f}')

elif a == 2:
    val_inicial = float(input('Digite aqui o valor inicial: '))
    apor_mensal = float(input('Digite aqui o valor de aporte mensal: '))
    rentabilidade = float(input('Digite aqui a rentabilidade esperada ao ano (recomendado 8 a 10 %): '))
    val_final = float(input('Quanto desejo ter no futuro? '))

    saldo = val_inicial
    rentabilidade_mes = ((1 + (rentabilidade/100))**(1/12) - 1)
    contador_meses = 0
   
    while saldo < val_final:
        saldo *= (1 + rentabilidade_mes)
        saldo += apor_mensal
        contador_meses += 1
    
    print(f'você precisa investir por {contador_meses} meses para atingir o valor desejado!')     
     
else:
    print('Dados inválidos, escolha entre a opção 1 e 2! ')
