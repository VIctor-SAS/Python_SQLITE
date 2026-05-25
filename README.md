Sistema Bancário com SQLite em Python

Este projeto é um exemplo simples de integração entre Python e banco de dados SQLite utilizando o módulo nativo sqlite3.

O código cria uma tabela de contas bancárias, permite inserir, listar, atualizar e deletar registros dentro do banco de dados.

Tecnologias Utilizadas
Python 3
SQLite3
Estrutura da Tabela

A tabela criada é chamada contas_bancarias.

Campo	Tipo	Descrição
id	INTEGER	Identificador único
titular	TEXT	Nome do titular da conta
saldo	FLOAT	Saldo da conta
cpf	TEXT	CPF único do titular
Funcionalidades
Criar banco de dados automaticamente
Criar tabela caso não exista
Inserir contas bancárias
Listar contas cadastradas
Atualizar saldo
Deletar registros
