print("=== Verificador de Combustível ===")

etanol = float(input("Digite o preço do etanol: "))
gasolina = float(input("Digite o preço da gasolina: "))

resultado = etanol / gasolina

print(f"Resultado da divisão: {resultado:.2f}")

if resultado < 0.7:
    print("Melhor abastecer com ETANOL")
else:
    print("Melhor abastecer com GASOLINA")




# Lembre-se: O etanol é melhor quando custa menos de 70% do preço da gasolina
# etanol = float(input("Digite o preço do etanol: "))
# gasolina = float(input("Digite o preço da gasolina: "))
# resultado = etanol / gasolina
# print(f"Resultado da divisão: {resultado:.2f}")      

#etanol = float(input())
# input() → recebe texto
# float() → converte para decimal
# etanol =
# → guarda na memória