from datetime import date, datetime, timedelta
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()
class database():
    def __init__(self):
        try: 
            self.mydb = mysql.connector.connect(
                host= "localhost", #local de hospedagem
                user= os.getenv("DB_USER"), #costuma ser o usuario padrao do mysql
                password= os.getenv("DB_PASSWORD"), #senha do banco de dados
                database= "task_manager" #nome do banco de dados
            )

            self.cursor = self.mydb.cursor()
            
            if self.mydb.is_connected():
                print(f"Conexão Estabelecida")
        except mysql.connector.Error as err:
            print(f"Erro ao conectar ao Database: {err}")

    #Criar nova tarefa no banco de dados         
    def create_task(self, usuario_id, name_task):
        try:
            add_task = ("INSERT INTO tasks (usuario_id, name_task, task_started) VALUES (%s, %s, %s)")

            task_started = datetime.now()
            values = (usuario_id, name_task, task_started)
            
            self.cursor.execute(add_task, values)
            self.mydb.commit()

            return True, "Tarefa criada com sucesso", self.cursor.lastrowid
        
        except mysql.connector.Error as err:
            return False, "Erro ao criar tarefa", err

    #Ler alguma tarefa do banco de dados
    def list_task(self, usuario_id):
        list_task = ("""SELECT
                        usuario.id AS user_id,
                        tasks.id AS task_id,
                        Nome,
                        Email,
                        name_task,
                        task_started,
                        task_finished,
                        completed
                     FROM usuario
                     JOIN tasks ON usuario.id = tasks.usuario_id
                     WHERE usuario.id = %s
                    """)
        user_id = (usuario_id,)

        self.cursor.execute(list_task, user_id)
        result = self.cursor.fetchall()
        return result
    
    #Atualizar alguma informação do banco de dados
    def update_task(self, usuario_id, name_task):
        try:
            update_task = ("""UPDATE tasks
                            SET name_task = %s
                            WHERE usuario_id = %s
                        """)
            changes = (name_task, usuario_id)

            self.cursor.execute(update_task, changes)
            self.mydb.commit()
            
            return print(f"Update feito com sucesso.")
            
        except mysql.connector.Error as err:
            return err

    #Deletar tarefa do banco de dados
    def delete_task(self, task_id):
        try:
            delete_task = ("""DELETE FROM tasks
                            WHERE id = %s
                        """)
            remove = (task_id,)
            
            self.cursor.execute(delete_task, remove)
            self.mydb.commit()
            
            return(f"Tarefa apagada com sucesso.")
            
        except mysql.connector.Error as err:
            return err

    #Marcar se a tarefa foi finalizada
    def finish_task(self, task_id):
        try:
            finish_task = ("""UPDATE tasks
                        SET task_finished = %s, completed = %s
                        WHERE id = %s
                        """)
            task_date = datetime.now()
            complete = True
            finish_changes = (task_date, complete, task_id)

            self.cursor.execute(finish_task, finish_changes)
            self.mydb.commit()

            return("Tarefa finalizada com sucesso!")

        except mysql.connector.Error as err:
            return err
        
