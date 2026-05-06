# O cliente deseja sacar dinheiro e o sistema precisa informar quantas notas serão entregues.

'''
INÍCIO

Receber valor do saque

SE valor <= 0
    Mostrar erro
SENÃO

    calcular notas de 100
    calcular resto

    calcular notas de 50
    calcular resto

    calcular notas de 20
    calcular resto

    calcular notas de 10
    calcular resto

Mostrar resultado

FIM
'''

print("=== Caixa Eletrônico ===")

valor = int(input("Digite o valor do saque: "))

if valor <= 0:
    print("Valor inválido.")
else:

    nota100 = valor // 100
    resto = valor % 100

    nota50 = resto // 50
    resto = resto % 50

    nota20 = resto // 20
    resto = resto % 20

    nota10 = resto // 10
    resto = resto % 10

    print("\nNotas entregues:")
    print(f"Notas de R$100: {nota100}")
    print(f"Notas de R$50: {nota50}")
    print(f"Notas de R$20: {nota20}")
    print(f"Notas de R$10: {nota10}")

    if resto > 0:
        print(f"Valor restante não disponível: R$ {resto}")
