from storage import carregar, salvar
from utils import lerint, lerstr
from datetime import datetime

def gerar_id(dados):
    if not dados:
        return 1
    return dados[-1]["id"] + 1

def adicionar():
    dados = carregar()

    nome = lerstr("📋 Tarefa: ").lower()
    importancia = lerint("🔢 Importância (1 a 5): ")

    tarefa = {
        "id": gerar_id(dados),
        "tarefa": nome,
        "importancia": importancia,
        "status": "pendente",
        "criado_em": datetime.now().strftime("%d/%m/%Y %H:%M")
    }

    dados.append(tarefa)
    salvar(dados)
    print("\n✅ Tarefa adicionada!\n")


def listar():
    dados = carregar()

    if not dados:
        print("\n❌ Nenhuma tarefa cadastrada\n")
        return

    for d in dados:
        print(f"""
ID: {d['id']}
Tarefa: {d['tarefa']}
Importância: {d['importancia']}
Status: {d['status']}
Criado em: {d['criado_em']}
------------------------
""")


def remover():
    dados = carregar()
    id_remover = lerint("ID para remover: ")

    novos = [d for d in dados if d["id"] != id_remover]

    if len(novos) == len(dados):
        print("❌ ID não encontrado\n")
        return

    salvar(novos)
    print("✅ Removido!\n")


def concluir():
    dados = carregar()
    id_busca = lerint("ID para concluir: ")

    for d in dados:
        if d["id"] == id_busca:
            d["status"] = "concluido"
            salvar(dados)
            print("✅ Concluído!\n")
            return

    print("❌ ID não encontrado\n")


while True:
    print("""
==== MENU ====
1 - Adicionar
2 - Listar
3 - Remover
4 - Concluir
0 - Sair
""")

    op = lerint("Opção: ")

    if op == 1:
        adicionar()
    elif op == 2:
        listar()
    elif op == 3:
        remover()
    elif op == 4:
        concluir()
    elif op == 0:
        print("Saindo...")
        break