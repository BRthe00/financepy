#1 BLOCO DE PREPARAÇÃO
import sqlite3
from datetime import datetime
from pathlib import Path

#2 CONEXÃO COM BANCO DE DADOS 
CAMINHO_BANCO = Path(__file__).resolve().parent / "financeiro.db"
conexao = sqlite3.connect(CAMINHO_BANCO)
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS movimentacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descricao TEXT NOT NULL,
        valor REAL NOT NULL,
        tipo TEXT NOT NULL,
        categoria TEXT NOT NULL,
        data TEXT NOT NULL
    )
""")
conexao.commit()


#3 FUNÇÕES
def ler_valor(mensagem, valor_atual=None):
    while True:
        texto = input(mensagem).strip().replace(",", ".")

        if texto == "" and valor_atual is not None:
            return valor_atual

        try:
            valor = float(texto)
        except ValueError:
            print("Valor inválido. Digite apenas números, por exemplo 150,50.")
            continue

        if valor <= 0:
            print("O valor precisa ser maior que zero.")
            continue

        return valor


def ler_texto(mensagem, texto_atual=None):
    while True:
       texto = input(mensagem).strip()

       if texto == ""and texto_atual is not None:
           return texto_atual

       if texto == "":
           print("Este campo é obrigatório. ")
           continue

       return texto

def ler_data(mensagem, data_atual=None):
    while True:
        texto = input(mensagem).strip()

        if texto == "" and data_atual is not None:
            return data_atual

        try:
            data_convertida = datetime.strptime(texto, "%Y-%m-%d")
        except ValueError:
            print("Data inválida. Use o formato AAAA-MM-DD, por exemplo 2026-11-01.")
            continue

        return data_convertida.strftime("%Y-%m-%d")



def relatorio_geral():
    print("===== RELATÓRIO FINANCEIRO =====")
    print()
    cursor.execute("SELECT SUM(valor) FROM movimentacoes WHERE tipo = 'Receita'")
    receitas = cursor.fetchone()[0]

    if receitas is None:
        receitas = 0

    print(f"Receitas: R$ {receitas:.2f}")


    cursor.execute("SELECT SUM(valor) FROM movimentacoes WHERE tipo = 'Despesa'")
    despesas = cursor.fetchone()[0]
   
    if despesas is None:
        despesas = 0

    print(f"Despesas: R$ {despesas:.2f}")


    saldo = receitas - despesas
    print(f"Saldo: R$ {saldo:.2f}")

    cursor.execute("SELECT COUNT(*) FROM movimentacoes")
    total_movimentacoes = cursor.fetchone()[0]
    print(f"Total de Movimentações: {total_movimentacoes}")



def despesas_por_categoria():
    print()
    print("DESPESAS POR CATEGORIA:")
    cursor.execute("SELECT categoria, SUM(valor) FROM movimentacoes WHERE tipo = 'Despesa' GROUP BY categoria")
    por_categoria = cursor.fetchall()

    if len(por_categoria) == 0:
        print("Nenhuma despesa cadastrada.")
        return

    for linha in por_categoria:
        print(f"{linha[0]}: R$ {linha[1]:.2f}")



def relatorio_periodo(data_inicio, data_fim):
    if data_inicio > data_fim:
        print()
        print("A data inicial não pode ser maior que a data final. ")
        return
    
    cursor.execute("SELECT descricao, valor, tipo, data FROM movimentacoes WHERE data BETWEEN ? AND ? ORDER BY data", (data_inicio, data_fim))    
    periodo = cursor.fetchall()
    print()
    print(f"MOVIMENTAÇÕES DE {data_inicio} A {data_fim}: ")

    if len(periodo) == 0:
        print("Nenhuma movimentação nesse período.")
        return

    for movimentacao in periodo:
        print(f"{movimentacao[3]} | {movimentacao[0]} | R$ {movimentacao[1]:.2f} | {movimentacao[2]}")


def cadastrar_movimentacao():
    print()
    print("===== NOVA MOVIMENTAÇÃO =====")
    descricao = ler_texto("Descrição: ")
    valor = ler_valor("Valor: ")
    tipo_opcao = input("Tipo (1- Receita, 2- Despesa): ")
    
    if tipo_opcao == "1":
        tipo = "Receita"
    elif tipo_opcao == "2":
        tipo = "Despesa"
    else:
        print("Tipo inválido. Cadastro cancelado.")
        return

    categoria = ler_texto("Categoria: ").capitalize()
    data = ler_data("Data (AAAA-MM-DD): ")

    cursor.execute(
        "INSERT INTO movimentacoes (descricao, valor, tipo, categoria, data) VALUES (?, ?, ?, ?, ?)", (descricao, valor, tipo, categoria, data)
    )
    conexao.commit()
    print("Movimentação cadastrada com sucesso! ")


def listar_movimentacoes():
    cursor.execute("SELECT id, data, descricao, valor, tipo, categoria FROM movimentacoes ORDER BY data, id")
    lista = cursor.fetchall()
        
    print()
    print("===== MOVIMENTAÇÕES =====")

    if len(lista) == 0:
        print("Nenhuma movimentação cadastrada")
        return
    for movimentacao in lista:
        print(f"[{movimentacao[0]}] {movimentacao[1]} | {movimentacao[2]} | R$ {movimentacao[3]:.2f} | {movimentacao[4]} | {movimentacao[5]}")
        

def editar_movimentacoes():
    listar_movimentacoes()
    print()

    id_mov = input("Digite o ID da movimentação que deseja editar: ").strip()

    cursor.execute("SELECT descricao, valor, tipo, categoria, data FROM movimentacoes WHERE id = ?", (id_mov,))
    registro = cursor.fetchone()

    if registro is None:
        print("ID não encontrado.")
        return

    print()
    print("Dados atuais: ")
    print(f"Descrição: {registro[0]}")
    print(f"Valor: R$ {registro[1]:.2f}")
    print(f"Tipo: {registro[2]}")
    print(f"Categoria: {registro[3]}")
    print(f"Data: {registro[4]}")

    print()
    print("Deixe em branco e aperte Enter para manter o valor atual")

    nova_descricao = ler_texto("Nova descrição: ", registro[0])

    novo_valor = ler_valor("Novo Valor: ", registro[1])

    novo_tipo = input("Novo tipo (1- Receita, 2- Despesa): ")
    if novo_tipo == "":
        novo_tipo = registro[2]
    elif novo_tipo == "1":
        novo_tipo = "Receita"
    elif novo_tipo == "2":
        novo_tipo = "Despesa"
    else:
        print("Tipo inválido. Edição cancelada.")
        return

    nova_categoria = ler_texto("Nova categoria: ", registro[3]).capitalize()


    nova_data = ler_data("Nova data (AAAA-MM-DD): ", registro[4])
    

    cursor.execute("UPDATE movimentacoes SET descricao = ?, valor = ?, tipo = ?, categoria = ?, data = ? WHERE id = ?",
                   (nova_descricao, novo_valor, novo_tipo, nova_categoria, nova_data, id_mov))
    conexao.commit()
    print("Movimentação atualizada com sucesso!")

def excluir_movimentacoes():
    
    listar_movimentacoes()
    print()
    id_mov = input("Digite o ID da movimentação que deseja excluir: ").strip()

    cursor.execute("SELECT descricao, valor, tipo, categoria, data FROM movimentacoes WHERE id = ?", (id_mov,))
    registro = cursor.fetchone()

    if registro is None:
        print("ID não encontrado.")
        return
    
    print()
    print(f"Você vai excluir: {registro[4]} | {registro[0]} | R$ {registro[1]:.2f} | {registro[2]} | {registro[3]}")
    confirmacao = input("Você tem certeza? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada!")
        return

    cursor.execute("DELETE FROM movimentacoes WHERE id = ?", (id_mov,))
    conexao.commit()
    print("Movimentação excluída com sucesso!")

    
#4 MENU

while True:

    print()
    print("===== FINANCEPY - CONTROLE FINANCEIRO =====")
    print("1. Cadastrar movimentação")
    print("2. Listar movimentações")
    print("3. Editar movimentação")
    print("4. Excluir movimentação")
    print("5. Relatório financeiro")
    print("6. Despesas por categoria")
    print("7. Movimentações por período")
    print("0. Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cadastrar_movimentacao()
    elif opcao == "2":
        listar_movimentacoes()
    elif opcao == "3":
        editar_movimentacoes()
    elif opcao == "4":
        excluir_movimentacoes()
    elif opcao == "5":
        relatorio_geral()
    elif opcao == "6":
        despesas_por_categoria()
    elif opcao == "7":
        data_inicio = ler_data("Data inicial (AAAA-MM-DD): ")
        data_fim = ler_data("Data final (AAAA-MM-DD): ")
        relatorio_periodo(data_inicio, data_fim)
    elif opcao == "0":
        print("Encerrando o programa.")
        break
    else:
        print("Opção inválida. Tente novamente.")
        
conexao.close()
      
