import banco
import usuarios
import empresas
import descartes
import consultas


def menu_usuarios() -> None:
    """
    Exibe o submenu de gerenciamento de usuários e direciona para cada operação.
    """
    while True:
        print("\n----- MENU USUÁRIOS -----")
        print("1 - Consultar usuários")
        print("2 - Inserir usuário")
        print("3 - Alterar usuário")
        print("4 - Excluir usuário")
        print("0 - Voltar")

        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        match escolha:
            case 1:
                usuarios.consultar_usuarios()
            case 2:
                usuarios.inserir_usuario()
            case 3:
                usuarios.alterar_usuario()
            case 4:
                usuarios.excluir_usuario()
            case 0:
                print("Voltando ao menu principal...")
                break
            case _:
                print("Opção inválida!")


def menu_empresas() -> None:
    """
    Exibe o submenu de gerenciamento de empresas coletoras e direciona para cada operação.
    """
    while True:
        print("\n----- MENU EMPRESAS -----")
        print("1 - Consultar empresas")
        print("2 - Inserir empresa")
        print("3 - Alterar empresa")
        print("4 - Excluir empresa")
        print("0 - Voltar")

        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        match escolha:
            case 1:
                empresas.consultar_empresas()
            case 2:
                empresas.inserir_empresa()
            case 3:
                empresas.alterar_empresa()
            case 4:
                empresas.excluir_empresa()
            case 0:
                print("Voltando ao menu principal...")
                break
            case _:
                print("Opção inválida!")


def menu_descartes() -> None:
    """
    Exibe o submenu de gerenciamento de descartes e direciona para cada operação.
    """
    while True:
        print("\n----- MENU DESCARTES -----")
        print("1 - Consultar descartes")
        print("2 - Inserir descarte")
        print("3 - Alterar descarte")
        print("4 - Excluir descarte")
        print("0 - Voltar")

        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        match escolha:
            case 1:
                descartes.consultar_descartes()
            case 2:
                descartes.inserir_descarte()
            case 3:
                descartes.alterar_descarte()
            case 4:
                descartes.excluir_descarte()
            case 0:
                print("Voltando ao menu principal...")
                break
            case _:
                print("Opção inválida!")


def menu_consultas() -> None:
    """
    Exibe o submenu de consultas com filtros e exportação JSON.
    """
    while True:
        print("\n----- MENU CONSULTAS -----")
        print("1 - Consultar descartes por categoria")
        print("2 - Consultar descartes por status")
        print("0 - Voltar")

        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        match escolha:
            case 1:
                consultas.consultar_por_categoria()
            case 2:
                consultas.consultar_por_status()
            case 0:
                print("Voltando ao menu principal...")
                break
            case _:
                print("Opção inválida!")


# ── ponto de entrada ──────────────────────────────────────────
if not banco.conectar():
    exit()

banco.inicializar_banco()

while True:
    print("\n╔══════════════════════════════════════╗")
    print("║   SpaceWaste — Gestão de Resíduos    ║")
    print("╚══════════════════════════════════════╝")
    print("1 - Gerenciar Usuários")
    print("2 - Gerenciar Empresas")
    print("3 - Gerenciar Descartes")
    print("4 - Consultas e Exportação")
    print("0 - Sair")

    try:
        escolha = int(input("Escolha uma opção: "))

        match escolha:
            case 1:
                menu_usuarios()
            case 2:
                menu_empresas()
            case 3:
                menu_descartes()
            case 4:
                menu_consultas()
            case 0:
                print("Encerrando SpaceWaste. Até logo!")
                banco.fechar_conexao()
                break
            case _:
                print("Opção inválida!")
    except ValueError:
        print("Digite apenas números.")