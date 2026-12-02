
from autenticacao import cadastrar_usuario, realizar_login
from getpass import getpass


def menu():
    while True:
        print("\n" + "=" * 48)
        print(" PROJETO INTEGRADOR - HASH E AUTENTICAÇÃO")
        print(" Algoritmo: Argon2id")
        print("=" * 48)
        print("1 - Cadastrar usuário")
        print("2 - Fazer login")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            print("\n=== CADASTRO DE USUÁRIO ===")

            usuario = input("Nome de usuário: ").strip()
            senha = getpass("Crie uma senha: ")
            confirmar_senha = getpass("Confirme sua senha: ")

            if not usuario or not senha:
                print("Preencha o usuário e a senha.")
                continue

            if senha != confirmar_senha:
                print("As senhas não coincidem. Tente novamente.")
                continue

            try:
                cadastrar_usuario(usuario, senha)
                print("Usuário cadastrado com sucesso!")
            except ValueError as erro:
                print(erro)

        elif opcao == "2":
            print("\n=== LOGIN ===")

            usuario = input("Nome de usuário: ").strip()
            senha = getpass("Senha: ")

            if realizar_login(usuario, senha):
                print("Login realizado com sucesso! Acesso permitido.")
            else:
                print("Falha no login. Usuário ou senha incorretos.")

        elif opcao == "0":
            print("Encerrando a aplicação...")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
