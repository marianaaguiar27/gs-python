import banco
import usuarios


def consultar_descartes() -> None:
    """
    Exibe todos os descartes registrados no banco, ordenados pelo ID.
    """
    try:
        print("\n----- CONSULTAR DESCARTES -----\n")

        script = f"""SELECT * FROM descartes ORDER BY id"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print("Não há descartes registrados!")
        else:
            for item in lista_dados:
                id, usuario_id, categoria, descricao, qtd, endereco, data, status = item
                print(
                    f"ID: {id} | Usuário ID: {usuario_id} | Categoria: {categoria} | {qtd} kg | Data: {data} | Status: {status}")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def inserir_descarte() -> None:
    """
    Solicita os dados do descarte, vincula a um usuário e insere no banco.
    """
    try:
        print("\n----- INSERIR DESCARTE -----\n")

        # mostra os usuários para o operador escolher o ID
        usuarios.consultar_usuarios()
        usuario_id = int(input("\nDigite o ID do usuário: "))

        # verifica se o usuário existe
        script = f"""SELECT * FROM usuarios WHERE id = {usuario_id}"""
        banco.cursor.execute(script)
        if len(banco.cursor.fetchall()) == 0:
            print("Usuário não encontrado!")
            return

        print("\nCategorias: 1 - Reciclável  |  2 - Orgânico  |  3 - Perigoso  |  4 - Eletrônico  |  5 - Entulho")
        opcao = input("Escolha a categoria: ")
        categorias = {"1": "Reciclável", "2": "Orgânico", "3": "Perigoso", "4": "Eletrônico", "5": "Entulho"}
        if opcao not in categorias:
            print("Categoria inválida!")
            return
        categoria = categorias[opcao]

        descricao = input("Descrição do resíduo: ")
        quantidade_kg = float(input("Quantidade estimada (kg): "))
        endereco = input("Endereço do descarte: ")
        data_registro = input("Data do registro (dd/mm/aaaa): ")

        print("Status: 1 - Aguardando coleta  |  2 - Coleta agendada  |  3 - Coletado")
        opcao_status = input("Escolha o status: ")
        status_opcoes = {"1": "Aguardando coleta", "2": "Coleta agendada", "3": "Coletado"}
        if opcao_status not in status_opcoes:
            print("Status inválido!")
            return
        status = status_opcoes[opcao_status]

        script = f"""INSERT INTO descartes (usuario_id, categoria, descricao, quantidade_kg, endereco, data_registro, status)
                     VALUES ({usuario_id}, '{categoria}', '{descricao}', {quantidade_kg}, '{endereco}', '{data_registro}', '{status}')"""
        banco.cursor.execute(script)
        banco.conn.commit()
        print("\nDescarte registrado com sucesso!")
    except ValueError:
        print("Valor inválido! Verifique os campos numéricos.")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def alterar_descarte() -> None:
    """
    Busca um descarte pelo ID e atualiza sua descrição, quantidade e status no banco.
    """
    try:
        print("\n----- ALTERAR DESCARTE -----\n")

        consultar_descartes()
        descarte_id = int(input("\nDigite o ID do descarte: "))

        script = f"""SELECT * FROM descartes WHERE id = {descarte_id}"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há descarte cadastrado com o ID = {descarte_id}")
        else:
            descricao = input("Nova descrição: ")
            quantidade_kg = float(input("Nova quantidade (kg): "))

            print("Status: 1 - Aguardando coleta  |  2 - Coleta agendada  |  3 - Coletado")
            opcao_status = input("Novo status: ")
            status_opcoes = {"1": "Aguardando coleta", "2": "Coleta agendada", "3": "Coletado"}
            if opcao_status not in status_opcoes:
                print("Status inválido!")
                return
            status = status_opcoes[opcao_status]

            script = f"""UPDATE descartes SET
                            descricao     = '{descricao}',
                            quantidade_kg = {quantidade_kg},
                            status        = '{status}'
                         WHERE id = {descarte_id}"""
            banco.cursor.execute(script)
            banco.conn.commit()
            print("\nDescarte alterado com sucesso!")
    except ValueError:
        print("Digite um número inteiro para o ID!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def excluir_descarte() -> None:
    """
    Busca um descarte pelo ID e o remove do banco após confirmação.
    """
    try:
        print("\n----- EXCLUIR DESCARTE -----\n")

        consultar_descartes()
        descarte_id = int(input("\nDigite o ID do descarte: "))

        script = f"""SELECT * FROM descartes WHERE id = {descarte_id}"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há descarte cadastrado com o ID = {descarte_id}")
        else:
            confirmar = input(f"Tem certeza que deseja excluir o ID {descarte_id}? (s/n): ")
            if confirmar.lower() == "s":
                script = f"""DELETE FROM descartes WHERE id = {descarte_id}"""
                banco.cursor.execute(script)
                banco.conn.commit()
                print("\nDescarte excluído com sucesso!")
            else:
                print("Exclusão cancelada.")
    except ValueError:
        print("Digite um número inteiro para o ID!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")