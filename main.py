
print("=== CALCULADORA ===")

while True:
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    operacao = input("Qual operacao deseja realizar? ")

    numero1 = float(input("Digite o primeiro numero: "))
    numero2 = float(input("Digite o segundo numero: "))

    if operacao == "1":
        resultado = numero1 + numero2
        print("Resultado:", resultado)

    elif operacao == "2":
        resultado = numero1 - numero2
        print("Resultado:", resultado)

    elif operacao == "3":
        resultado = numero1 * numero2
        print("Resultado:", resultado)

    elif operacao == "4":
        if numero2 == 0:
            print("Não é possível dividir por zero.")
        else:
            resultado = numero1 / numero2
            print("Resultado:", resultado)

    else:
        print("Operação inválida.")

    resposta = input("Deseja fazer outra operação? (s/n): ")

    if resposta == "n":
        print("Calculadora encerrada.")
        break
