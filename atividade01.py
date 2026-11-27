def calcula_multa(peso):
    if peso >= 100:
        excesso = peso - 100
        multa = excesso * 4
        return multa
    else:
        return 0


peso = float(input("informe o peso dos peixes: "))

multa = calcula_multa(peso)

if multa > 0:
    print(f'valor da multa: R$ {multa:.2f}')
else:
    print('não houve excesso. Sem multa')



