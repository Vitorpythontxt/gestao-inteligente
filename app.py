
from urllib.parse import urlencode

from flask import (
    Flask,
    redirect,
    render_template,
    request,
    url_for
)

from banco import conectar_banco

app = Flask(__name__)


def remover_utms_se_existir():
    utms_presentes = [
        chave for chave in request.args
        if chave.startswith("utm_")
    ]

    if not utms_presentes:
        return None

    parametros_restantes = {
        chave: valor
        for chave, valor in request.args.items()
        if not chave.startswith("utm_")
    }

    destino = url_for("inicio")

    if parametros_restantes:
        destino = f"{destino}?{urlencode(parametros_restantes)}"

    return redirect(destino)


@app.route("/")
def inicio():
    redirecionamento = remover_utms_se_existir()

    if redirecionamento:
        return redirecionamento

    busca = request.args.get("q", "").strip()
    conexao = conectar_banco()

    if conexao is None:
        return "Erro ao conectar com o banco de dados."

    cursor = None

    try:
        cursor = conexao.cursor()

        # TOTAL DE EMPRESAS
        cursor.execute("""
            SELECT COUNT(*)
            FROM public.empresas;
        """)

        total_empresas = cursor.fetchone()[0]

        # LISTA DE EMPRESAS E PARTICIPAÇÃO
        cursor.execute("""
            SELECT
                id,
                nome,
                ramo,
                participou_treinamento,
                melhorou_decisao,
                participa_rede_apoio
            FROM public.empresas
            ORDER BY nome;
        """)

        empresas = cursor.fetchall()

        # TOTAL DE QUESTIONÁRIOS
        cursor.execute("""
            SELECT COUNT(*)
            FROM public.respostas;
        """)

        total_respostas = cursor.fetchone()[0]

        # INDICADORES DE PARTICIPAÇÃO E RESULTADOS
        cursor.execute("""
            SELECT
                COUNT(*) FILTER (
                    WHERE participou_treinamento IS TRUE
                ),
                COUNT(*) FILTER (
                    WHERE participou_treinamento IS TRUE
                    AND melhorou_decisao IS NOT NULL
                ),
                COUNT(*) FILTER (
                    WHERE participou_treinamento IS TRUE
                    AND melhorou_decisao IS TRUE
                ),
                COUNT(*) FILTER (
                    WHERE participa_rede_apoio IS TRUE
                )
            FROM public.empresas;
        """)

        (
            total_participantes,
            total_avaliados_decisao,
            total_melhoraram_decisao,
            total_rede_apoio,
        ) = cursor.fetchone()

        # PERCENTUAL DE MELHORIA NA TOMADA DE DECISÃO
        percentual_melhoria_decisao = 0.0

        if total_avaliados_decisao > 0:
            percentual_melhoria_decisao = (
                total_melhoraram_decisao
                / total_avaliados_decisao
            ) * 100

        # MÉDIAS DE GASTOS E SATISFAÇÃO
        cursor.execute("""
            SELECT
                COALESCE(AVG(gasto_insumos), 0),
                COALESCE(AVG(gasto_funcionarios), 0),
                COALESCE(AVG(nota_satisfacao), 0),
                COUNT(nota_satisfacao)
            FROM public.respostas;
        """)

        (
            media_insumos,
            media_funcionarios,
            media_satisfacao,
            total_feedbacks
        ) = cursor.fetchone()

        # COMPARAÇÃO ANTES E DEPOIS DO TREINAMENTO
        cursor.execute("""
            SELECT
                momento_avaliacao,
                COALESCE(AVG(faturamento_mensal), 0),
                COALESCE(
                    AVG(gasto_insumos + gasto_funcionarios), 0
                ),
                COUNT(*)
            FROM public.respostas
            GROUP BY momento_avaliacao;
        """)

        comparativo_raw = cursor.fetchall()

        comparativo = {
            "antes": {
                "vendas": 0.0,
                "custos": 0.0,
                "qtd": 0
            },
            "depois": {
                "vendas": 0.0,
                "custos": 0.0,
                "qtd": 0
            },
        }

        for momento, vendas, custos, qtd in comparativo_raw:

            chave = (
                "depois"
                if momento and "depois" in momento.lower()
                else "antes"
            )

            comparativo[chave] = {
                "vendas": float(vendas),
                "custos": float(custos),
                "qtd": qtd,
            }

        # VARIAÇÃO PERCENTUAL DAS VENDAS
        variacao_vendas = 0.0

        if (
            comparativo["antes"]["vendas"] > 0
            and comparativo["depois"]["vendas"] > 0
        ):
            variacao_vendas = (
                (
                    comparativo["depois"]["vendas"]
                    - comparativo["antes"]["vendas"]
                )
                / comparativo["antes"]["vendas"]
            ) * 100

        # CONSULTA DOS QUESTIONÁRIOS
        sql_respostas = """
            SELECT
                e.nome,
                e.ramo,
                r.momento_avaliacao,
                r.faturamento_mensal,
                r.gasto_insumos,
                r.gasto_funcionarios,
                r.eficiencia_operacional,
                r.gerenciamento_estoque,
                r.nota_satisfacao,
                r.dificuldade_organizacao,
                r.mes_referencia
            FROM public.respostas r
            INNER JOIN public.empresas e
                ON e.id = r.empresa_id
        """

        parametros = []

        # BUSCA DINÂMICA
        if busca:
            termo = f"%{busca}%"

            sql_respostas += """
                WHERE e.nome ILIKE %s
                   OR e.ramo ILIKE %s
                   OR COALESCE(r.momento_avaliacao, '') ILIKE %s
                   OR COALESCE(r.eficiencia_operacional, '') ILIKE %s
                   OR COALESCE(r.gerenciamento_estoque, '') ILIKE %s
                   OR COALESCE(r.dificuldade_organizacao, '') ILIKE %s
            """

            parametros.extend([termo] * 6)

        sql_respostas += """
            ORDER BY r.mes_referencia DESC, r.id DESC;
        """

        cursor.execute(sql_respostas, parametros)

        respostas = cursor.fetchall()

        # ENVIAR DADOS PARA O HTML
        return render_template(
            "index.html",

            total_empresas=total_empresas,
            total_respostas=total_respostas,

            empresas=empresas,

            total_participantes=total_participantes,
            total_avaliados_decisao=total_avaliados_decisao,
            total_melhoraram_decisao=total_melhoraram_decisao,
            percentual_melhoria_decisao=percentual_melhoria_decisao,
            total_rede_apoio=total_rede_apoio,

            media_insumos=float(media_insumos),
            media_funcionarios=float(media_funcionarios),
            media_satisfacao=float(media_satisfacao),
            total_feedbacks=total_feedbacks,

            comparativo=comparativo,
            variacao_vendas=variacao_vendas,

            respostas=respostas,
            busca=busca,
        )

    except Exception as erro:
        print("Erro ao carregar a página:", repr(erro))
        return "Erro ao carregar os dados."

    finally:
        if cursor:
            cursor.close()

        conexao.close()


# ATUALIZAR PARTICIPAÇÃO DOS EMPRESÁRIOS
@app.route("/atualizar_empresa/<int:empresa_id>", methods=["POST"])
def atualizar_empresa(empresa_id):

    conexao = conectar_banco()

    if conexao is None:
        return "Erro ao conectar com o banco de dados."

    cursor = None

    try:
        cursor = conexao.cursor()

        participou = (
            request.form.get("participou_treinamento") == "on"
        )

        participa_rede = (
            request.form.get("participa_rede_apoio") == "on"
        )

        decisao_form = request.form.get(
            "melhorou_decisao", ""
        )

        if participou and decisao_form == "true":
            melhorou = True

        elif participou and decisao_form == "false":
            melhorou = False

        else:
            melhorou = None

        cursor.execute(
            """
            UPDATE public.empresas
            SET
                participou_treinamento = %s,
                melhorou_decisao = %s,
                participa_rede_apoio = %s
            WHERE id = %s;
            """,
            (
                participou,
                melhorou,
                participa_rede,
                empresa_id
            )
        )

        if cursor.rowcount == 0:
            conexao.rollback()
            return "Empresa não encontrada.", 404

        conexao.commit()

        return redirect(url_for("inicio"))

    except Exception as erro:
        conexao.rollback()

        print(
            "Erro ao atualizar empresa:",
            repr(erro)
        )

        return "Erro ao atualizar os dados da empresa."

    finally:
        if cursor:
            cursor.close()

        conexao.close()


if __name__ == "__main__":
    app.run(debug=True)
