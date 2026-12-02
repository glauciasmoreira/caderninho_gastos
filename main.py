import csv   # ferramenta pronta do Python para mexer com planilhas .csv
import os    # ferramenta para ver se um arquivo existe

ARQUIVO = "gastos.csv"   # nome da planilha onde os gastos ficam guardados


def adicionar_gasto():
    descricao = input("O que você comprou? ")
    valor_texto = input("Quanto custou? (ex: 12,50) ")
    valor = float(valor_texto.replace(",", "."))   # troca vírgula por ponto e vira número

    # abre a planilha no modo "a" (acrescentar) e grava uma linha nova
    with open(ARQUIVO, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([descricao, valor])
    print("✅ Gasto salvo!")


def mostrar_gastos():
    if not os.path.exists(ARQUIVO):
        print("Nenhum gasto cadastrado ainda.")
        return

    total = 0
    with open(ARQUIVO, encoding="utf-8") as f:
        for descricao, valor in csv.reader(f):
            print(f"- {descricao}: R$ {float(valor):.2f}")
            total = total + float(valor)
    print(f"💰 Total: R$ {total:.2f}")


# o menu fica repetindo até a pessoa escolher sair
while True:
    print("\n=== CADERNINHO DE GASTOS ===")
    print("1 - Adicionar gasto")
    print("2 - Ver gastos")
    print("3 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_gasto()
    elif opcao == "2":
        mostrar_gastos()
    elif opcao == "3":
        print("Até logo!")
        break
    else:
        print("Opção inválida, tente de novo.")