print("=== SISTEMA INTELIGENTE DE ESTACIONAMENTO ===")

quantidade_veiculos = 0
valor_total = 0
maior_pagamento = 0
menor_pagamento = 0

while True:

    tipo = input("\nDigite o tipo do veículo (moto/carro/caminhonete) ou 'fim' para encerrar: ").lower()

    if tipo == "fim":
        break

    if tipo != "moto" and tipo != "carro" and tipo != "caminhonete":
        print("Tipo de veículo inválido.")
        continue

    horas = int(input("Digite a quantidade de horas estacionadas: "))

    if horas <= 0 or horas > 24:
        print("Quantidade de horas inválida.")
        continue

    # Definindo valor da hora
    if tipo == "moto":
        valor_hora = 5

    elif tipo == "carro":
        valor_hora = 10

    else:
        valor_hora = 15

    valor_pagamento = valor_hora * horas

    # Aplicando desconto
    if horas > 10:
        desconto = valor_pagamento * 0.20
        valor_pagamento = valor_pagamento - desconto

    elif horas > 6:
        desconto = valor_pagamento * 0.10
        valor_pagamento = valor_pagamento - desconto

    # Atualizando estatísticas
    quantidade_veiculos += 1
    valor_total += valor_pagamento

    # Maior pagamento
    if valor_pagamento > maior_pagamento:
        maior_pagamento = valor_pagamento

    # Menor pagamento
    if menor_pagamento == 0:
        menor_pagamento = valor_pagamento

    elif valor_pagamento < menor_pagamento:
        menor_pagamento = valor_pagamento

    # Exibindo resultado individual
    print("\n=== RECIBO ===")
    print(f"Tipo do veículo: {tipo}")
    print(f"Horas estacionadas: {horas}")
    print(f"Valor a pagar: R$ {valor_pagamento:.2f}")

# Relatório final
print("\n=== RELATÓRIO FINAL ===")

print(f"Quantidade de veículos: {quantidade_veiculos}")
print(f"Valor total arrecadado: R$ {valor_total:.2f}")

if quantidade_veiculos > 0:

    media = valor_total / quantidade_veiculos

    print(f"Maior pagamento: R$ {maior_pagamento:.2f}")
    print(f"Menor pagamento: R$ {menor_pagamento:.2f}")
    print(f"Média arrecadada: R$ {media:.2f}")

else:
    print("Nenhum veículo foi registrado.")