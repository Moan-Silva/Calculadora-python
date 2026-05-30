print("====CALCULADORA====")
def adição(num1, num2):
    return num1 + num2
def subtração(num1, num2):
    return num1 - num2
def multiplicação(num1, num2):
    return num1 * num2
def divisão(num1, num2):
    if num2 != 0:
        return num1 / num2
    else:
        return None
def potencia(num1, num2):
    return num1 ** num2
def raiz(num1):
    if num1 >= 0:
        return num1 ** 0.5
    else:
        return None
def porcentagem(num1, num2):
    return (num1 * num2) / 100
def separar(expressao, operador):
    partes = expressao.split(operador)
    if len(partes) == 2:
        try:
            num1 = float(partes[0])
            num2 = float(partes[1])
            return num1, num2
        except ValueError:
            print("Entrada inválida. Por favor, digite números válidos.")
            return None, None
    else:
        print("Expressão inválida. Por favor, tente novamente.")
        return None, None
def processar(expressao, operador, funcao):
    num1, num2 = separar(expressao, operador)
    if num1 is None or num2 is None:
        return None
    return funcao(num1, num2)
while True:
    expressao = input("Digite a expressão (ex: 5 + 3) ou 'sair' para encerrar: ")
    if expressao.lower() == 'sair':
        print("Encerrando a calculadora. Até mais!")
        break
    expressao = expressao.replace(" ", "")
    if '+' in expressao:
        resultado = processar(expressao, '+', adição)
    elif '-' in expressao:
        resultado = processar(expressao, '-', subtração)
    elif '*' in expressao:
        resultado = processar(expressao, '*', multiplicação)
    elif '/' in expressao:
        resultado = processar(expressao, '/', divisão)
        if resultado is None:
            print("Erro: Divisão por zero não é permitida.")
            continue
    elif '^' in expressao:
        resultado = processar(expressao, '^', potencia)
    elif '√' in expressao:
        try:
            num1 = float(expressao.replace('√', ''))
            resultado = raiz(num1)

            if resultado is None:
                print("Erro: Raiz quadrada de número negativo não é permitida.")
                continue

        except ValueError:
            print("Entrada inválida. Por favor, digite um número válido.")
            continue
    elif '%' in expressao:
        resultado = processar(expressao, '%', porcentagem)
    else:
        print("Operação inválida. Por favor, tente novamente.")
        continue
    print(f"Resultado: {resultado}")