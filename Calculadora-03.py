print("====CALCULADORA====")
while True:
    numero1 = float(input("Digite o primeiro número: "))
    operacao = input("Digite a operação (+, -, *, /): ")
    numero2 = float(input("Digite o segundo número: "))
    if operacao == "+":
        resultado = numero1 + numero2
    elif operacao == "-":
        resultado = numero1 - numero2
    elif operacao == "*":
        resultado = numero1 * numero2
    elif operacao == "/":
        if numero2 != 0:
            resultado = numero1 / numero2
        else:
            print("Erro: Divisão por zero não é permitida.")
            continue
    else:
        print("Operação inválida.")
        continue
    print("Resultado: ", resultado)
    sair = input("Deseja sair? (s/n): ")
    if sair == "s":
        break