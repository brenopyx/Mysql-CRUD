# MySQL CRUD

<img src="https://flagcdn.com/24x18/br.png" height="12" valign="middle"> [Português](#português) | <img src="https://flagcdn.com/24x18/gb.png" height="12" valign="middle"> [English](#english)

## Português

### Sobre
Projeto para praticar SQL + Python, com objetivo de criar um CRUD junto a um banco de dados (MySQL).

### Funcionalidades
- Criar tarefa
- Listar tarefas por usuário
- Atualizar tarefa
- Marcar tarefa como concluída
- Deletar tarefa

### Estrutura do Banco de Dados
O banco de dados é composto por duas tabelas: **usuarios** e **tasks**. A tabela usuario armazena as informações de quem usa o sistema, como nome e email. Já a tabela tasks guarda tarefas cadastradas, cada uma vinculada a um usuário através de chave estrangeira (ForeignKey) **usuario_id**. Essa relação garante que cada tarefa tenha sempre um responsável associado. Além disso, tasks controla o ciclo de vida da tarefa por meio das colunas **task_started** (data de criação), **task_finished** (data de conclusão, preenchida apenas quando a tarefa é finalizada) e **completed** (indica se a tarefa foi concluída).

### Tecnologias Utilizadas
- Python 3.14
- MySQL

### Bibliotecas
- mysql-connector-python

### Aprendizado
Nesse projeto pude entender melhor sobre modelagem e relacionamento entre tabelas no banco de dados, segurança básica para evitar SQL Injection, praticar boas práticas de código e resoluções de alguns bugs.

### Próximos passos
Este projeto representa a base conceitual antes da evolução para uma API REST completa, prevista na próxima fase de estudos, que incluirá FastAPI, PostgreSQL, autenticação JWT, containerização com Docker.

## English

### About
SQL + Python learning project, with the goal of creating a CRUD functionality in conjunction with a database (MySQL)

### Functionalities
- Create task
- List task by user
- Update task
- Mark task as completed
- Delete task

### Structure of Database
The database consists of two tables: **usuarios** and **tasks**. The user table stores information about who uses the system, such as name and e-mail. The tasks table stores registered task, each one linked to a user through the foreign key **usuario_id**. This relationship ensures that each task always has a person responsible for it. In addition, tasks controls the task lifecycle through the columns **task_started** (creation date) and **task_finished** (completion date) and **completed** (indicates whether the task has been completed)

### Tecnologies Used
- Python 3.14
- MySQL

### Library
- mysql-connector-python

### Experience
In this project, I was able to better understand database table modeling and relationships, basic security to prevent SQL injection, practice good coding practices, and resolve some bugs.

### Next Steps
This project represents the conceptual foundation before evolving into a complete REST API, planned for the next phase of studies, which will include FastAPI, PostgreSQL, JWT authentication and Docker.
