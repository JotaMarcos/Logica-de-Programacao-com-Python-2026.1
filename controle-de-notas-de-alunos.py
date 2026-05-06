# A coordenação deseja um sistema simples para registrar notas dos alunos.

''''
INÍCIO

Criar lista de alunos

Enquanto desejar cadastrar:

    Receber nome
    Receber nota 1
    Receber nota 2

    Calcular média

    Verificar aprovação

    Salvar dados

Mostrar relatório final

FIM

'''

print("=== Sistema Acadêmico ===")

alunos = []

continuar = "s"

while continuar == "s":

    nome = input("\nDigite o nome do aluno: ")

    nota1 = float(input("Digite a nota 1: "))
    nota2 = float(input("Digite a nota 2: "))

    media = (nota1 + nota2) / 2

    if media >= 7:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    aluno = {
        "nome": nome,
        "media": media,
        "situacao": situacao
    }

    alunos.append(aluno)

    continuar = input("\nDeseja continuar? (s/n): ")

print("\n=== RELATÓRIO FINAL ===")

for aluno in alunos:

    print(f"\nAluno: {aluno['nome']}")
    print(f"Média: {aluno['media']:.2f}")
    print(f"Situação: {aluno['situacao']}")