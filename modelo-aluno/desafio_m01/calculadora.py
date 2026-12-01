# Desafio M01 · Calculadora de terminal
# Enunciado: aulas/M01_fundamentos/desafio/apostila.md no material do curso
contas = 0

print("calculadora")

while True:
    print("\n1-Somar 2-Subtrair 3-Multiplicar 4-Dividir")
    print("5-Potência 6-Resto 0-Sair")

    opcao = input("Opção: ")

    if opcao == "0":
        print(f"contas realizadas: {contas}. fim!")
        break

    elif opcao == "1" or opcao == "2" or opcao == "3" or opcao == "4" or opcao == "5" or opcao == "6":

        n1 = float(input("primeiro número: "))
        n2 = float(input("segundo número: "))

        if opcao == "1":
            resultado = n1 + n2
            print(f"{n1:.2f} + {n2:.2f} = {resultado:.2f}")

        elif opcao == "2":
            resultado = n1 - n2
            print(f"{n1:.2f} - {n2:.2f} = {resultado:.2f}")

        elif opcao == "3":
            resultado = n1 * n2
            print(f"{n1:.2f} * {n2:.2f} = {resultado:.2f}")

        elif opcao == "4":
            if n2 == 0:
                print("nao da para dividir por zero!")
                continue
            else:
                resultado = n1 / n2
                print(f"{n1:.2f} / {n2:.2f} = {resultado:.2f}")

        elif opcao == "5":
            resultado = n1 ** n2
            print(f"{n1:.2f} ** {n2:.2f} = {resultado:.2f}")

        elif opcao == "6":
            if n2 == 0:
                print("nao da para dividir por zero!")
                continue
            else:
                resultado = n1 % n2
                print(f"{n1:.2f} % {n2:.2f} = {resultado:.2f}")

        contas += 1

    else:
        print("Opção invalida. Escolha de 0 a 6.")
        continue

