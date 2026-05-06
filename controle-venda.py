print("=== Sistema de Vendas ===")

contador = 0
total = 0

venda = float(input("Digite o valor da venda ou -1 para sair: "))

while venda != -1:

    contador += 1
    total += venda

    venda = float(input("Digite o valor da venda ou -1 para sair: "))

if contador > 0:
    media = total / contador
else:
    media = 0

print(f"\nQuantidade de vendas: {contador}")
print(f"Total vendido: R$ {total:.2f}")
print(f"Média das vendas: R$ {media:.2f}")




''' 
    1. Não entendem variável
    Então explique como:
    “caixa”
    “espaço na memória”
    
    2. Não entendem repetição
    Explique:
    “Enquanto a condição for verdadeira, repete.”

    3. Não entendem comparação
    Exemplos:
    > maior
    < menor
    >= maior igual
    <= menor igual
    == igual
    != diferente

'''