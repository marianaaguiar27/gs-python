import json
import banco


def consultar_por_categoria() -> None:
    """
    Busca descartes filtrados por categoria (SELECT + WHERE) e permite
    exportar o resultado para um arquivo JSON.
    """
    try:
        print("\n----- CONSULTAR POR CATEGORIA -----\n")

        categorias = {"1": "Reciclável", "2": "Orgânico", "3": "Perigoso", "4": "Eletrônico", "5": "Entulho"}

        print("Categorias: 1 - Reciclável  |  2 - Orgânico  |  3 - Perigoso  |  4 - Eletrônico  |  5 - Entulho")
        opcao = input("Escolha a categoria: ")

        if opcao not in categorias:
            print("Opção inválida!")
            return

        categoria = categorias[opcao]

        script = f"""SELECT * FROM descartes WHERE categoria = '{categoria}' ORDER BY id"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há descartes da categoria '{categoria}'!")
        else:
            print(f"\nDescartes da categoria '{categoria}':\n")
            for item in lista_dados:
                id, usuario_id, cat, descricao, qtd, endereco, data, status = item
                print(f"ID: {id} | Usuário ID: {usuario_id} | {qtd} kg | Data: {data} | Status: {status}")

            # exportação para JSON
            exportar = input("\nDeseja exportar para JSON? (s/n): ")
            if exportar.lower() == "s":
                lista_exportar = []
                for item in lista_dados:
                    id, usuario_id, cat, descricao, qtd, endereco, data, status = item
                    lista_exportar.append({
                        "id": id,
                        "usuario_id": usuario_id,
                        "categoria": cat,
                        "descricao": descricao,
                        "quantidade_kg": float(qtd) if qtd else 0,
                        "endereco": endereco,
                        "data_registro": data,
                        "status": status
                    })
                nome_arquivo = f"descartes_{categoria.lower()}.json"
                with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
                    json.dump(lista_exportar, arquivo, indent=4, ensure_ascii=False)
                print(f"Exportado com sucesso para '{nome_arquivo}'!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")


def consultar_por_status() -> None:
    """
    Busca descartes filtrados por status (SELECT + WHERE) e permite
    exportar o resultado para um arquivo JSON.
    """
    try:
        print("\n----- CONSULTAR POR STATUS -----\n")

        status_opcoes = {"1": "Aguardando coleta", "2": "Coleta agendada", "3": "Coletado"}

        print("Status: 1 - Aguardando coleta  |  2 - Coleta agendada  |  3 - Coletado")
        opcao = input("Escolha o status: ")

        if opcao not in status_opcoes:
            print("Opção inválida!")
            return

        status = status_opcoes[opcao]

        script = f"""SELECT * FROM descartes WHERE status = '{status}' ORDER BY id"""
        banco.cursor.execute(script)
        lista_dados = banco.cursor.fetchall()

        if len(lista_dados) == 0:
            print(f"Não há descartes com status '{status}'!")
        else:
            print(f"\nDescartes com status '{status}':\n")
            for item in lista_dados:
                id, usuario_id, categoria, descricao, qtd, endereco, data, st = item
                print(f"ID: {id} | Usuário ID: {usuario_id} | Categoria: {categoria} | {qtd} kg | Data: {data}")

            # exportação para JSON
            exportar = input("\nDeseja exportar para JSON? (s/n): ")
            if exportar.lower() == "s":
                lista_exportar = []
                for item in lista_dados:
                    id, usuario_id, categoria, descricao, qtd, endereco, data, st = item
                    lista_exportar.append({
                        "id": id,
                        "usuario_id": usuario_id,
                        "categoria": categoria,
                        "descricao": descricao,
                        "quantidade_kg": float(qtd) if qtd else 0,
                        "endereco": endereco,
                        "data_registro": data,
                        "status": st
                    })
                nome_arquivo = f"descartes_{status.replace(' ', '_').lower()}.json"
                with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
                    json.dump(lista_exportar, arquivo, indent=4, ensure_ascii=False)
                print(f"Exportado com sucesso para '{nome_arquivo}'!")
    except Exception as erro:
        print(f"Erro na transação do BD: {erro}")
