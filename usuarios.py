import banco


def consultar_usuarios() -> None:
    """
    Exibe todos os usuários cadastrados no banco, ordenados pelo ID.
    """
    try:
        print("\n----- CONSULTAR USUÁRIOS -----\n")

        script = f"""SELECT * FROM usuarios ORDER BY id"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print("Não há usuários cadastrados!")
        else:
            for item in lista_dados:
                id, nome, email, telefone, tipo, cep, endereco = item
                print(f"ID: {id} | Nome: {nome} | Email: {email} | Tipo: {tipo}")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def inserir_usuario() -> None:
    """
    Solicita os dados do usuário e insere um novo registro no banco.
    """
    try:
        print("\n----- INSERIR USUÁRIO -----\n")

        nome = input("Nome: ")
        email = input("Email: ")
        telefone = input("Telefone: ")

        print("Tipo: 1 - Cidadão  |  2 - Empresa")
        opcao = input("Escolha o tipo: ").strip()  # .strip() remove espaços vazios ou \n acidentais

        if opcao == "1":
            tipo = "Cidadão"
        elif opcao == "2":
            tipo = "Empresa"
        else:
            print("Tipo inválido!")
            return
        script = f"""INSERT INTO usuarios (nome, email, telefone, tipo)
                     VALUES ('{nome}', '{email}', '{telefone}', '{tipo}')"""
        banco.cursor.execute(script)
        banco.conn.commit()
        print("\nUsuário inserido com sucesso!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def alterar_usuario() -> None:
    """
    Busca um usuário pelo ID e atualiza seus dados no banco.
    """
    try:
        print("\n----- ALTERAR USUÁRIO -----\n")

        consultar_usuarios()
        usuario_id = int(input("\nDigite o ID do usuário: "))

        script = f"""SELECT * FROM usuarios WHERE id = {usuario_id}"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há usuário cadastrado com o ID = {usuario_id}")
        else:
            nome = input("Novo nome: ")
            email = input("Novo email: ")
            telefone = input("Novo telefone: ")

            script = f"""UPDATE usuarios SET
                            nome     = '{nome}',
                            email    = '{email}',
                            telefone = '{telefone}'
                         WHERE id = {usuario_id}"""
            banco.cursor.execute(script)
            banco.conn.commit()
            print("\nUsuário alterado com sucesso!")
    except ValueError:
        print("Digite um número inteiro para o ID!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def excluir_usuario() -> None:
    """
    Busca um usuário pelo ID e o remove do banco após confirmação.
    """
    try:
        print("\n----- EXCLUIR USUÁRIO -----\n")

        consultar_usuarios()
        usuario_id = int(input("\nDigite o ID do usuário: "))

        script = f"""SELECT * FROM usuarios WHERE id = {usuario_id}"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há usuário cadastrado com o ID = {usuario_id}")
        else:
            confirmar = input(f"Tem certeza que deseja excluir o ID {usuario_id}? (s/n): ")
            if confirmar.lower() == "s":
                script = f"""DELETE FROM usuarios WHERE id = {usuario_id}"""
                banco.cursor.execute(script)
                banco.conn.commit()
                print("\nUsuário excluído com sucesso!")
            else:
                print("Exclusão cancelada.")
    except ValueError:
        print("Digite um número inteiro para o ID!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")