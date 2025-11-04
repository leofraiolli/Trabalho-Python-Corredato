# menu.py
# Programa principal que exibe o menu interativo

import os
import modulo_calculos

def listar_outros_programas():
    """Lista os programas disponíveis na pasta 'outros_programas'"""
    pasta = "outros_programas"
    arquivos = os.listdir(pasta)
    py_files = [f for f in arquivos if f.endswith(".py")]

    if not py_files:
        print("Nenhum programa encontrado.")
        return

    print("\nProgramas disponíveis:")
    for i, prog in enumerate(py_files, start=1):
        print(f"{i}. {prog}")

    try:
        escolha = int(input("Escolha o número do programa para executar: "))
        if 1 <= escolha <= len(py_files):
            caminho = os.path.join(pasta, py_files[escolha - 1])
            os.system(f"python {caminho}")
        else:
            print("Opção inválida.")
    except ValueError:
        print("Entrada inválida. Digite um número.")

def mostrar_menu():
    """Exibe o menu principal"""
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Executar módulo de cálculos")
        print("2. Executar outros programas")
        print("3. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            modulo_calculos.executar_calculos()
        elif opcao == "2":
            listar_outros_programas()
        elif opcao == "3":
            print("Saindo do programa... Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    mostrar_menu()
