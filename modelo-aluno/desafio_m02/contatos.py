"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
def cadastrar(agenda, nome, telefone, email=""):
    """cadastra um contato."""

    if nome == "":
        return False

    for pessoa in agenda:
        if pessoa["nome"].lower() == nome.lower():
            return False

    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email
    }

    agenda.append(contato)
    return True


def listar(agenda):
    """mostra os contatos da agenda."""

    ordem = sorted(agenda, key=lambda x: x["nome"].lower())

    for i, pessoa in enumerate(ordem, start=1):
        print(i, "-", pessoa["nome"], "|",
              pessoa["telefone"], "|", pessoa["email"])


def buscar(agenda, nome):
    """procura um contato pelo nome."""

    encontrados = []

    for pessoa in agenda:
        if nome.lower() in pessoa["nome"].lower():
            encontrados.append(pessoa)

    return encontrados


def editar(agenda, nome, telefone="", email=""):
    """Edita um contato."""

    for pessoa in agenda:
        if pessoa["nome"].lower() == nome.lower():

            if telefone != "":
                pessoa["telefone"] = telefone

            if email != "":
                pessoa["email"] = email

            return True

    return False


def excluir(agenda, nome):
    """Exclui um contato."""

    for pessoa in agenda:
        if pessoa["nome"].lower() == nome.lower():
            agenda.remove(pessoa)
            return True

    return False
