print("====== CALCULADORA ======")
def pedir_numero():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    return num1, num2
while True:
    try:
        print("Escolha a operação:")
        print("1. Adição")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        print("5. Potenciação")
        print("6. Raiz Quadrada")
        print("7. Sair")
        escolha = int(input("Digite o número da operação desejada: "))
        if escolha == 1:
            num1, num2 = pedir_numero()
            resultado = num1 + num2
        elif escolha == 2:
            num1, num2 = pedir_numero()
            resultado = num1 - num2
        elif escolha == 3:
            num1, num2 = pedir_numero()
            resultado = num1 * num2
        elif escolha == 4:
            num1, num2 = pedir_numero()
            if num2 != 0:
                resultado = num1 / num2
            else:
                print("Erro: Divisão por zero não é permitida.")
                continue
        elif escolha == 5:
            num1 = float(input("Digite a base: "))
            num2 = float(input("Digite o expoente: "))
            resultado = num1 ** num2
        elif escolha == 6:
            num = float(input("Digite o número: "))
            if num >= 0:
                resultado = num ** 0.5
            else:
                print("Erro: Número negativo não é permitido.")
                continue
        elif escolha == 7:
            print("Saindo da calculadora...")
            break
        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")
        print("Resultado: ", resultado)
    except ValueError:
        print("Entrada inválida. Por favor, digite um número válido.")