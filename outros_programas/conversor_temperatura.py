# conversor_temperatura.py
# Converte Celsius para Fahrenheit

def main():
    try:
        celsius = float(input("Digite a temperatura em Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C = {fahrenheit}°F")
    except ValueError:
        print("Erro: valor inválido.")

if __name__ == "__main__":
    main()
