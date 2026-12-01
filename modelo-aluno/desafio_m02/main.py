"""Menu do gerenciador de contatos (Desafio do Módulo 02)."""
import contatos


def main():

    agenda = []

    while True:

        print("agenda de contatos")
        print("1-cadastrar")
        print("2-listar")
        print("3-Buscar")
        print("4-editar")
        print("5-excluir")
        print("0-Sair")

        opcao = input("Digite uma opção: ")

        if opcao == "1":

            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")

            if contatos.cadastrar(agenda, nome, telefone, email):
                print("contato salvo")
            else:
                print("esse nome ja existe ou esta vazio.")

        elif opcao == "2":

            if len(agenda) == 0:
                print("Não tem contatos ainda.")
            else:
                contatos.listar(agenda)

        elif opcao == "3":

            nome = input("que nome deseja procurar? ")
            resultado = contatos.buscar(agenda, nome)

            if len(resultado) > 0:
                contatos.listar(resultado)
            else:
                print("não achei esse contato.")

        elif opcao == "4":

            nome = input("Nome do contato: ")
            telefone = input("Novo telefone (Enter para manter): ")
            email = input("Novo email (Enter para manter): ")

            if contatos.editar(agenda, nome, telefone, email):
                print("Contato atualizado!")
            else:
                print("Contato não encontrado.")

        elif opcao == "5":

            nome = input("Qual contato deseja excluir? ")

            if contatos.excluir(agenda, nome):
                print("Contato apagado!")
            else:
                print("esse contato nao existe.")

        elif opcao == "0":

            print("Adeus!")
            print("você tem", len(agenda), "contato(s) na agenda.")
            break

        else:
            print("opção invalida")


if __name__ == "__main__":
    main()


