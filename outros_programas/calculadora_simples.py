# calculadora_simples.py
# Programa fictício de exemplo

def main():
    print("Calculadora simples: soma de dois números")
    try:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        print(f"Resultado: {a + b}")
    except ValueError:
        print("Erro: valor inválido.")

if __name__ == "__main__":
    main()
