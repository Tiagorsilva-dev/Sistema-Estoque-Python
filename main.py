import sqlite3
from tkinter import messagebox

class Sistema_de_Cadatro_Produtos:
    def __init__(self):
        self.conn=sqlite3.connect("produtos.db")
        self.c=self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.c.execute("""CREATE TABLE IF NOT EXISTS produtos(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       nome TEXT NOT NULL,
                       marca TEXT NOT NULL,
                       codigo TEXT NOT NULL,
                       referencia TEXT NOT NULL,
                       fornecedor TEXT NOT NULL,
                       preco_compra REAL NOT NULL,
                       preco_venda REAL NOT NULL,
                       quantidade INTEGER NOT NULL,
                       foto TEXT,
                       data_cadastro TEXT NOT NULL,
                       data_ultima_venda TEXT NOT NULL )""")
        
        self.conn.commit()

    def registro_de_produtos(self,produto):
        self.c.execute("""INSERT INTO produtos(nome,marca,codigo,referencia,fornecedor,preco_compra,preco_venda,quantidade,foto,data_cadastro,data_ultima_venda) VALUES(?,?,?,?,?,?,?,?,?,?,?)""",produto)

        self.conn.commit()
        messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso")
    
    def buscar_produtos(self,valor):
        self.c.execute("""SELECT * FROM produtos
                       WHERE nome LIKE ?
                       OR marca LIKE ?  
                       OR codigo LIKE ?
                       OR referencia LIKE ?
                       OR fornecedor LIKE ?""",
                       ('%'+valor+'%','%'+valor+'%','%'+valor+'%','%'+valor+'%','%'+valor+'%',))
        
        return self.c.fetchall()
    
    def atualizacao_produtos(self,novos_valores):
        self.c.execute("""UPDATE produtos
                       SET nome = ?,marca = ?,codigo = ?,referencia = ?,fornecedor = ?,preco_compra = ?,preco_venda = ?,quantidade = ?,foto = ?,data_ultima_venda = ?
                       WHERE id = ?""", novos_valores)
        
        self.conn.commit()

    def deletar (self,id):
        self.c.execute("DELETE FROM produtos WHERE id = ?",(id,))
        self.conn.commit()
        messagebox.showinfo("Sucesso", f"Produto com id {id} teve o cadastro excluído")

if __name__ == "__main__":
    sistema = Sistema_de_Cadatro_Produtos()