while True:
    numero1 = float(input("digite o primeiro número: "))
    numero2 = float(input("digite o segundo número: "))
    resultado = numero1 + numero2
    print("resultado:",resultado)
    sair = input("deseja encerrar? (s/n): ")
    if sair == "s" :
        break