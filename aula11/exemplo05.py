print('\nMedia de produção por funcionários')
print(34*"=")

try:
    total_produtos = float(input('Vendidos: '))
    vendedores = int(input('Qtd Vendedores: '))
    media = total_produtos / vendedores

except Exception as e: #e é a variável
    print(f'Erro inesperado. {e}')

else:
    print(34*"=")
    print(f'Média: {media:.2f} ')

finally:
    print('Operação finalizada.')

print('\nPrograma encerrado. ')
