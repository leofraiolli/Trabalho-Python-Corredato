# modulo_calculos.py
# Módulo responsável por realizar operações matemáticas básicas

def adicao(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Erro: divisão por zero!"

def potencia(a, b):
    return a ** b

def executar_calculos():
    """Função principal que solicita números e mostra os resultados"""
    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        print(f"\nResultados das operações:")
        print(f"{num1} + {num2} = {adicao(num1, num2)}")
        print(f"{num1} - {num2} = {subtracao(num1, num2)}")
        print(f"{num1} * {num2} = {multiplicacao(num1, num2)}")
        print(f"{num1} / {num2} = {divisao(num1, num2)}")
        print(f"{num1} ^ {num2} = {potencia(num1, num2)}\n")

    except ValueError:
        print("Erro: valor inválido! Digite apenas números.")
