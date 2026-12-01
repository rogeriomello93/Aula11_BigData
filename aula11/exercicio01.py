print('\nBem vindo ao Banco BIG DATA!!')
print(29*"=")

try:
    saldo_inicial = 1000
    saque = float(input('Digite o valor desejado para saque: '))
    valor_min = 10
    saldo_final = saldo_inicial - saque
    if saque > saldo_inicial:
        print('Você não tem saldo suficiente.')

    elif saque < valor_min:
        print('O valor minimo para saque é de R$10,00')

    else:
        print(f'Saque realizado com sucesso! Aguarde a contagem das notas! \nSeu saldo é de R$ {saldo_final}')

except Exception as e: #e é a variável
    print(f'Erro inesperado. {e}')
except KeyboardInterrupt:
    print('\nOperação cancelada pelo usuário')

finally:
    print('Obrigado por utilizar o Banco BIG DATA!')
    

