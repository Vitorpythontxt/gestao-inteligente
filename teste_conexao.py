
from banco import conectar_banco

conexao = conectar_banco()

if conexao:
    print("Conexão com o banco realizada!")

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM public.empresas;
    """)

    quantidade = cursor.fetchone()[0]

    print("Empresas cadastradas:", quantidade)

    cursor.close()
    conexao.close()

else:
    print("Não foi possível conectar ao banco.")
