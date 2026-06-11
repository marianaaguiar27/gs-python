import oracledb

# variáveis globais — ficam disponíveis para todos os módulos
conn = None
cursor = None


def conectar():
    """
    Solicita login e senha e conecta ao banco Oracle da FIAP.
    Retorna True se conectou com sucesso, False se falhou.
    """
    global conn, cursor
    login = input("Usuário: ")
    senha = input("Senha: ")

    try:
        conn = oracledb.connect(
            user=login,
            password=senha,
            host="oracle.fiap.com.br",
            port=1521,
            service_name="ORCL"
        )
        cursor = conn.cursor()
        print("Conexão estabelecida com sucesso!")
        return True
    except Exception as erro:
        print(f"Erro: {erro}")
        return False


def inicializar_banco():
    """
    Cria as tabelas do sistema no banco Oracle se ainda não existirem.
    Tabelas criadas: usuarios, descartes, empresas.
    """
    try:
        cursor.execute("""
                       CREATE TABLE usuarios
                       (
                           id       NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                           nome     VARCHAR2(100),
                           email    VARCHAR2(100),
                           telefone VARCHAR2(20),
                           tipo     VARCHAR2(20),
                           cep      VARCHAR2(9),
                           endereco VARCHAR2(200)
                       )
                       """)
        conn.commit()
    except Exception:
        pass  # tabela já existe, ignora

    # cria a tabela de descartes se não existir
    try:
        cursor.execute("""
                       CREATE TABLE descartes
                       (
                           id            NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                           usuario_id    NUMBER,
                           categoria     VARCHAR2(50),
                           descricao     VARCHAR2(300),
                           quantidade_kg NUMBER,
                           endereco      VARCHAR2(200),
                           data_registro VARCHAR2(10),
                           status        VARCHAR2(30)
                       )
                       """)
        conn.commit()
    except Exception:
        pass  # tabela já existe, ignora

    # cria a tabela de empresas se não existir
    try:
        cursor.execute("""
                       CREATE TABLE empresas
                       (
                           id            NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                           nome          VARCHAR2(100),
                           cnpj          VARCHAR2(18),
                           telefone      VARCHAR2(20),
                           tipos_aceitos VARCHAR2(200),
                           endereco      VARCHAR2(200)
                       )
                       """)
        conn.commit()
    except Exception:
        pass  # tabela já existe, ignora

    print("Banco de dados pronto!")


def fechar_conexao():
    """Fecha a conexão com o banco de dados Oracle."""
    conn.close()
    print("Conexão encerrada.")