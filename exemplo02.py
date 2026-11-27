

def dobro(x):
  res = x * 2
  return res


def triplo(x):
  res = x * 3
  return res


def quadrado(x):
  res = x ** 2
  return res


valor = float(input('informe um valor: '))

print("""
[2] - Dobro
[3] - triplo
[4] - Quadrado
""")

opcao = int(input('informe a opção: '))

match opcao: 
  case 2:
    dobro_num = dobro(valor)

  case 3:
    triplo_num = triplo(valor)
    print(f'o dobro é {triplo_num}')

  case 4:
    quadrado_num = quadrado(valor)
    # print(f'O dobro é {quadrado_num} ')

  case _:
      resultado = 'Opção invalida'
      # print('opção invalida')


print(f'resultado: {resultado} ')





