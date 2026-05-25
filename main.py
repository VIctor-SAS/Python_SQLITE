import sqlite3


conexao = sqlite3.connect('banco.db')
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS contas_bancarias (
                id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, 
               titular TEXT NOT NULL,
               saldo FLOAT NOT NULL,
               cpf TEXT NOT NULL UNIQUE
               )""")

# cursor.execute("""INSERT INTO contas_bancarias (
#    titular, saldo, cpf) VALUES
#    ('Emilly', 13450, '03274912345')""")

cursor.execute("SELECT * FROM contas_bancarias")
contas = cursor.fetchall()
# cursor.execute("DELETE FROM contas_bancarias WHERE id = 1")
cursor.execute("UPDATE contas_bancarias SET saldo = 15000 WHERE id = 2")

for conta in contas:
    print(f"""
id: {conta[0]} - 
titular: {conta[1]} - 
saldo: {conta[2]} - 
CPF: {conta[3]}
          """)


conexao.commit()