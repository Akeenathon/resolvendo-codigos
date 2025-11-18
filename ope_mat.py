# Operações matemáticas básicas em Python


number1 = int(input("Digite o primeiro número: "))
number2 = int(input("Digite o segundo número: "))
operacao = input("Digite a operação (+, -, *, /): ")
if operacao == "+":
    resultado = number1 + number2
    print(f"O resultado da adição é: {resultado}")
elif operacao == "-":
    resultado = number1 - number2
    print(f"O resultado da subtração é: {resultado}")
elif operacao == "*":
    resultado = number1 * number2
    print(f"O resultado da multiplicação é: {resultado}")
elif operacao == "/":
    if number2 != 0:
        resultado = number1 / number2
        print(f"O resultado da divisão é: {resultado}")
    else:
        print("Erro: Divisão por zero não é permitida.")
else:
    print("Operação inválida. Por favor, escolha entre +, -, * ou /.")


# Fim do código