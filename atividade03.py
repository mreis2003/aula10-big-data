# Importando Bibliotecas
import random

def soma(x,y):
  r = x+y
  return r


def subtrair(x,y):
  r = x-y
  return r


def multiplicar(x,y):
  r = x*y
  return r


def dividir(x,y):
  r = x/y
  return r



#num1 = float(input('informe o numero: '))
#num2 = float(input('informe o numero: '))
num1 = random.randint(10, 100)
num2 = randon.randint(1, 10)
print(f'numero{num1} e numero {num2}')


print("""
[1] - Soma
[2] - subtração
[3] - muliplicação
[4] - divisão
""" )

opcao = float(input('resultado da operação'))

match opcao: 
  case 1:
    resultado = soma(num1, num2)

  case 2:
    resultado = subtrair(num1, num2)


  case 3:
    resultado = multiplicar(num1, num2)


  case 4
:
    resultado = dividir(num1, num2)


  case _:
    resultado = 'Opção invalida'



print(f'resultado: {resultado} ')