# tabuada.py
# Mostra a tabuada de um número

def main():
    try:
        num = int(input("Digite um número para ver a tabuada: "))
        for i in range(1, 11):
            print(f"{num} x {i} = {num * i}")
    except ValueError:
        print("Erro: valor inválido.")

if __name__ == "__main__":
    main()
