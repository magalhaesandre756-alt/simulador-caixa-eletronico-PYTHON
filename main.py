opcao = 0

saldo = float(input("Digite o valor do saldo: "))

while saldo < 0:
    print("Saldo invalido. Digite um valor maior ou igual a 0.")
    saldo = float(input("Digite o valor do saldo: "))

while opcao != 4:
    print("---MENU---")
    print("1. Consultar Saldo")
    print("2. Sacar")
    print("3. Depositar")
    print("4. Sair")

    opcao= int(input("Escolha a opcao desejada: "))

    if opcao == 1:
        print(f" Seu saldo e de {saldo:.2f}")

    elif opcao == 2:
        valor = float(input("Digite o valor do saque: "))

        if valor <= 0 :
            print("Valor de saque invalido. ")
        elif valor > saldo:
            print("Saldo insuficiente. ")
        else:
            saldo -= valor
            print(f"Saque realizado. Saldo atual: {saldo:.2f}")

    elif opcao == 3:
        valor = float(input("Digite o valor do deposito: "))
        if valor > 0:
            saldo += valor
            print(f"Deposito realizado. Saldo atual: {saldo:.2f}")
        else:
            print("Valor de deposito invalido. ")

    elif opcao == 4:
        print("Operacao encerrada. ")

    else:
        print("Opcao invalida. ")