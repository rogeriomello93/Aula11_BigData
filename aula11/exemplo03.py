for v in range(3):  
    print('\nMedia de produção por funcionários')
    print(34*"=")

    try:
        total_produtos = float(input('Vendidos: '))
        vendedores = int(input('Qtd Vendedores: '))
        media = total_produtos / vendedores
        print(f'Média: {media:.2f} ')

    except (ValueError, ZeroDivisionError):
        print('\nErro! Informe apenas numeros e Qtd de vendedores não pode ser zero')

    except KeyboardInterrupt:
        print('\nPrograma encerrado pelo usuario')