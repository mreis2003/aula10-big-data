def calcula_bonus(v):
    b = v * 0.10
    s = s + b
    return b, s

# Inicio do codigo
META = 12000


venda = float(input('informe a venda do vendedor: '))
salario = float(input(' informe o salario: '))


if venda >= META:
    # chama a função p/ bônus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nvalor do bonûs R$ {bonus} ')
    print(f'salario com bônus R$ {novo_salario} ')

else:
    print('sem Bônus')
    print(f'Salario: R$ {salario} ')
