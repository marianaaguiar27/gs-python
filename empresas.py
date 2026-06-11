import banco


def consultar_empresas() -> None:
    """
    Exibe todas as empresas coletoras cadastradas no banco, ordenadas pelo ID.
    """
    try:
        print("\n----- CONSULTAR EMPRESAS -----\n")

        script = f"""SELECT * FROM empresas ORDER BY id"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print("Não há empresas cadastradas!")
        else:
            for item in lista_dados:
                id, nome, cnpj, telefone, tipos_aceitos, endereco = item
                print(f"ID: {id} | Nome: {nome} | CNPJ: {cnpj} | Aceita: {tipos_aceitos}")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def inserir_empresa() -> None:
    """
    Solicita os dados da empresa e insere um novo registro no banco.
    """
    try:
        print("\n----- INSERIR EMPRESA -----\n")

        nome = input("Nome da empresa: ")
        cnpj = input("CNPJ: ")
        telefone = input("Telefone: ")
        endereco = input("Endereço: ")

        print("\nTipos de resíduo aceitos (separe por vírgula):")
        print("1 - Reciclável  |  2 - Orgânico  |  3 - Perigoso  |  4 - Eletrônico  |  5 - Entulho")
        opcoes = input("Opções: ").split(",")
        categorias = {"1": "Reciclável", "2": "Orgânico", "3": "Perigoso", "4": "Eletrônico", "5": "Entulho"}
        tipos_aceitos = ", ".join(
            categorias[o.strip()]
            for o in opcoes
            if o.strip() in categorias
        )
        if not tipos_aceitos:
            print("Nenhum tipo válido selecionado!")
            return

        script = f"""INSERT INTO empresas (nome, cnpj, telefone, tipos_aceitos, endereco)
                     VALUES ('{nome}', '{cnpj}', '{telefone}', '{tipos_aceitos}', '{endereco}')"""
        banco.cursor.execute(script)
        banco.conn.commit()
        print("\nEmpresa cadastrada com sucesso!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def alterar_empresa() -> None:
    """
    Busca uma empresa pelo ID e atualiza seus dados no banco.
    """
    try:
        print("\n----- ALTERAR EMPRESA -----\n")

        consultar_empresas()
        empresa_id = int(input("\nDigite o ID da empresa: "))

        script = f"""SELECT * FROM empresas WHERE id = {empresa_id}"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há empresa cadastrada com o ID = {empresa_id}")
        else:
            nome = input("Novo nome: ")
            telefone = input("Novo telefone: ")
            endereco = input("Novo endereço: ")

            script = f"""UPDATE empresas SET
                            nome     = '{nome}',
                            telefone = '{telefone}',
                            endereco = '{endereco}'
                         WHERE id = {empresa_id}"""
            banco.cursor.execute(script)
            banco.conn.commit()
            print("\nEmpresa alterada com sucesso!")
    except ValueError:
        print("Digite um número inteiro para o ID!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def excluir_empresa() -> None:
    """
    Busca uma empresa pelo ID e a remove do banco após confirmação.
    """
    try:
        print("\n----- EXCLUIR EMPRESA -----\n")

        consultar_empresas()
        empresa_id = int(input("\nDigite o ID da empresa: "))

        script = f"""SELECT * FROM empresas WHERE id = {empresa_id}"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há empresa cadastrada com o ID = {empresa_id}")
        else:
            confirmar = input(f"Tem certeza que deseja excluir o ID {empresa_id}? (s/n): ")
            if confirmar.lower() == "s":
                script = f"""DELETE FROM empresas WHERE id = {empresa_id}"""
                banco.cursor.execute(script)
                banco.conn.commit()
                print("\nEmpresa excluída com sucesso!")
            else:
                print("Exclusão cancelada.")
    except ValueError:
        print("Digite um número inteiro para o ID!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")