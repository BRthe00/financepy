## Capturas de tela

![Menu do FinancePy](menu.png)


# FinancePy

Sistema de controle financeiro pessoal que roda no terminal, feito com Python e SQLite. É o meu primeiro projeto de programação com banco de dados. Primeiro projeto completo após 6 meses de estudo, desenvolvido do zero sem geração de código por IA para consolidar os fundamentos.

## O que o programa faz

- Cadastrar receitas e despesas
- Listar todas as movimentações
- Editar e excluir movimentações
- Relatório financeiro: receitas, despesas, saldo e total de movimentações
- Despesas agrupadas por categoria
- Consulta de movimentações por período

## Tecnologias usadas

- Python 3
- SQLite (biblioteca `sqlite3`, que já vem com o Python)
- VS Code e DB Browser for SQLite

## Como executar

1. Instale o Python 3 (python.org).
2. Baixe o projeto: no GitHub, clique no botão verde **Code** e depois em **Download ZIP**. Descompacte a pasta.
3. Abra o terminal dentro da pasta e rode:

```
python3 main.py
```

O banco de dados (`financeiro.db`) é criado automaticamente na primeira vez que o programa roda.

## Menu do programa

```
===== FINANCEPY - CONTROLE FINANCEIRO =====
1. Cadastrar movimentação
2. Listar movimentações
3. Editar movimentação
4. Excluir movimentação
5. Relatório financeiro
6. Despesas por categoria
7. Movimentações por período
0. Sair
```

## O que aprendi neste projeto

- **Persistência de dados com Python e SQLite:** criação automática do schema e implementação de um CRUD completo (`INSERT`, `SELECT`, `UPDATE`, `DELETE`) com `commit()` e encerramento da conexão.

- **Consultas SQL para relatórios:** uso de `SUM`, `COUNT`, `GROUP BY`, `BETWEEN` e `ORDER BY`, tratando retornos `None` quando ainda não há registros no banco.

- **Prevenção de SQL Injection:** todas as consultas com entrada do usuário utilizam queries parametrizadas (`?`), em vez de concatenar strings diretamente no SQL.

- **Validação e reaproveitamento de código:** organização em funções e criação de validadores reutilizáveis (`ler_texto`, `ler_valor`, `ler_data`) com `try/except`, convertendo vírgula para ponto em valores decimais (ex.: `150,50`) e permitindo manter o valor atual ao editar (pressionando Enter).

- **Padronização de datas e caminhos:** validação e formatação no padrão `AAAA-MM-DD` com `datetime` (o que garante comparação, ordenação e filtros corretos no SQLite) e uso de `pathlib` para resolver o caminho do `financeiro.db`, independente da pasta de execução.

- **Regras de negócio e segurança no uso:** bloqueio de valores `<= 0`, validação de período inválido (data inicial maior que a final), checagem de ID existente antes de editar/excluir e confirmação antes de remover registros.


## Próximos passos

- Separar o código em arquivos (módulos)
- Exportar relatórios para Excel
- Filtros por mês e ano
- Interface gráfica

## Autor

Breno Ribeiro - https://www.linkedin.com/in/breno-ribeiro-620b09195/
