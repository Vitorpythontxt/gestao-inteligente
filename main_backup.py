
import json
import os
from datetime import datetime

ARQUIVO = "empresas.json"

# Empresas participantes do projeto
EMPRESAS = {
    "1": {
        "nome": "Zelopet",
        "ramo": "Pet shop"
    },
    "2": {
        "nome": "GF - Georgia Fernandes Salão",
        "ramo": "Beleza e estética"
    },
    "3": {
        "nome": "Sampa Mix",
        "ramo": "Comércio e varejo"
    },
    "4": {
        "nome": "Lave Aqui Lavanderia 24 Horas",
        "ramo": "Lavanderia"
    },
    "5": {
        "nome": "7 Eletrônica",
        "ramo": "Eletrônicos"
    }
}

def carregar_dados():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return []

def salvar_dados(empresas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(empresas, arquivo, ensure_ascii=False, indent=4)

def cadastrar_empresa(empresas):
    print("\n=== EMPRESAS PARTICIPANTES ===")

    for codigo, empresa in EMPRESAS.items():
        print(f"{codigo} - {empresa['nome']} ({empresa['ramo']})")

    escolha = input("\nSelecione a empresa: ")

    if escolha not in EMPRESAS:
        print("Empresa não encontrada.")
        return

    selecionada = EMPRESAS[escolha]

    print("\n=== QUESTIONÁRIO ===")
    print("Empresa:", selecionada["nome"])
    print("Ramo:", selecionada["ramo"])

    print("\n1. Há quanto tempo a empresa atua no mercado?")
    print("1 - Menos de 1 ano")
    print("2 - De 1 a 3 anos")
    print("3 - De 4 a 6 anos")
    print("4 - De 7 a 10 anos")
    print("5 - Mais de 10 anos")

    tempo = input("Resposta: ")

    print("\n2. Qual é o gasto médio mensal com insumos?")
    insumos = float(input("Valor em R$: "))

    print("\n3. Qual é o gasto médio mensal com funcionários?")
    funcionarios = float(input("Valor em R$: "))

    print("\n4. Qual é a principal dificuldade da empresa?")
    print("1 - Adaptação às demandas")
    print("2 - Reconhecimento de prioridades")
    print("3 - Organização com os gastos")
    print("4 - Outra")

    dificuldades = {
        "1": "Adaptação às demandas",
        "2": "Reconhecimento de prioridades",
        "3": "Organização com os gastos",
        "4": "Outra"
    }

    dificuldade = input("Resposta: ")

    registro = {
        "nome": selecionada["nome"],
        "ramo": selecionada["ramo"],
        "tempo_no_mercado": tempo,
        "gasto_insumos": insumos,
        "gasto_funcionarios": funcionarios,
        "principal_dificuldade": dificuldades.get(
            dificuldade, "Não informado"
        ),
        "data_registro": datetime.now().strftime("%d/%m/%Y")
    }

    empresas.append(registro)
    salvar_dados(empresas)

    print("\nQuestionário registrado com sucesso!")

def consultar_empresas(empresas):
    print("\n=== RESULTADOS DOS QUESTIONÁRIOS ===")

    if not empresas:
        print("Nenhum questionário registrado.")
        return

    for empresa in empresas:
        print("\n--------------------------------")
        print("Empresa:", empresa["nome"])
        print("Ramo:", empresa["ramo"])
        print("Tempo no mercado:", empresa["tempo_no_mercado"])
        print("Gasto com insumos: R$", empresa["gasto_insumos"])
        print("Gasto com funcionários: R$", empresa["gasto_funcionarios"])
        print("Principal dificuldade:", empresa["principal_dificuldade"])
        print("Data do registro:", empresa["data_registro"])

def menu():
    empresas = carregar_dados()

    while True:
        print("\n===== SISTEMA DE ANÁLISE DE DADOS =====")
        print("1 - Preencher questionário de uma empresa")
        print("2 - Consultar questionários registrados")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_empresa(empresas)
        elif opcao == "2":
            consultar_empresas(empresas)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida.")

menu()
