print(" ==== Calculadora ==== ")
while True:
        print("1.Adição")
        print("2.Subtração")
        print("3.Multiplicação")
        print("4.Divisão")
        print("5.Potenciação")
        print("6.Raiz Quadrada")
        print("7.Sair")
        escolha = input("Escolha a operação desejada: ")
        if escolha == "1":
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            resultado = num1 + num2
        elif escolha == "2":
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            resultado = num1 - num2
        elif escolha == "3":
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            resultado = num1 * num2
        elif escolha == "4":
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            if num2 != 0:
                resultado = num1 / num2
            else:
                print("Erro: Divisão por zero não é permitida.")
                continue
        elif escolha == "5":
            num1 = float(input("Digite a base: "))
            num2 = float(input("Digite o expoente: "))
            resultado = num1 ** num2
        elif escolha == "6":
            num = float(input("Digite o número: "))
            if num >= 0:
                resultado = num ** 0.5
            else:
                print("Erro: Raiz quadrada de número negativo não é permitida.")
                continue
        elif escolha == "7":
            print("Saindo da calculadora. Até mais!")
            break
        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")
            continue
        print("Resultado: ", resultado)