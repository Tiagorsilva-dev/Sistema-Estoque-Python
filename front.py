import tkinter as tk
from tkinter import ttk, messagebox
from main import Sistema_de_Cadatro_Produtos

sistema = Sistema_de_Cadatro_Produtos()

root = tk.Tk()
root.title("Sistema de Estoque")
root.geometry("1300x720")
root.configure(bg="#1f1f2e")

# ------------------ ESTILO ------------------

style = ttk.Style()
style.theme_use("default")

style.configure(
    "Treeview",
    background="#2b2b3c",
    foreground="white",
    rowheight=28,
    fieldbackground="#2b2b3c"
)

style.map("Treeview", background=[("selected","#4e4eff")])

# ------------------ TOPO ------------------

titulo = tk.Label(
    root,
    text="SISTEMA DE ESTOQUE",
    font=("Arial",22,"bold"),
    bg="#1f1f2e",
    fg="white"
)

titulo.pack(pady=10)

# ------------------ CONTAINER ------------------

container = tk.Frame(root,bg="#1f1f2e")
container.pack(fill="both",expand=True,padx=15,pady=10)

# =================================================
# ESQUERDA - CADASTRO
# =================================================

frame_cadastro = tk.Frame(container,bg="#2b2b3c",width=260)
frame_cadastro.pack(side="left",fill="y",padx=10)

titulo_cadastro = tk.Label(
    frame_cadastro,
    text="Cadastrar Produto",
    font=("Arial",14,"bold"),
    bg="#2b2b3c",
    fg="white"
)

titulo_cadastro.pack(pady=10)

def campo(nome):

    label = tk.Label(frame_cadastro,text=nome,bg="#2b2b3c",fg="white")
    label.pack(anchor="w",padx=10)

    entry = tk.Entry(frame_cadastro,width=25)
    entry.pack(padx=10,pady=4)

    return entry

entry_nome = campo("Nome")
entry_marca = campo("Marca")
entry_codigo = campo("Código")
entry_referencia = campo("Referência")
entry_fornecedor = campo("Fornecedor")
entry_compra = campo("Preço Compra")
entry_venda = campo("Preço Venda")
entry_qtd = campo("Quantidade")

def cadastrar():

    produto = (
        entry_nome.get(),
        entry_marca.get(),
        entry_codigo.get(),
        entry_referencia.get(),
        entry_fornecedor.get(),
        float(entry_compra.get()),
        float(entry_venda.get()),
        int(entry_qtd.get()),
        "",
        "2026-03-09",
        "2026-03-09"
    )

    sistema.registro_de_produtos(produto)
    carregar_produtos()

btn_cadastrar = tk.Button(
    frame_cadastro,
    text="➕ Cadastrar",
    bg="#4e4eff",
    fg="white",
    width=20,
    height=2,
    command=cadastrar
)

btn_cadastrar.pack(pady=15)

# =================================================
# CENTRO
# =================================================

frame_centro = tk.Frame(container,bg="#1f1f2e")
frame_centro.pack(fill="both",expand=True)

# ------------------ BUSCA ------------------

frame_busca = tk.Frame(frame_centro,bg="#1f1f2e")
frame_busca.pack(fill="x",pady=5)

entry_busca = tk.Entry(frame_busca,width=40,font=("Arial",11))
entry_busca.pack(side="left",padx=5)

def buscar():

    valor = entry_busca.get()

    tabela.delete(*tabela.get_children())

    resultados = sistema.buscar_produtos(valor)

    for produto in resultados:
        tabela.insert("",tk.END,values=produto[:9])

btn_buscar = tk.Button(
    frame_busca,
    text="🔍 Buscar",
    bg="#3c9cff",
    fg="white",
    width=12,
    command=buscar
)

btn_buscar.pack(side="left")

# pesquisa automática
entry_busca.bind("<KeyRelease>", lambda e: buscar())

# ------------------ TABELA ------------------

colunas = (
"id","nome","marca","codigo",
"referencia","fornecedor",
"compra","venda","quantidade"
)

frame_tabela = tk.Frame(frame_centro)
frame_tabela.pack(fill="both",expand=True)

tabela = ttk.Treeview(
    frame_tabela,
    columns=colunas,
    show="headings"
)

for col in colunas:

    tabela.heading(col,text=col.upper())
    tabela.column(col,width=120)

scroll = ttk.Scrollbar(
    frame_tabela,
    orient="vertical",
    command=tabela.yview
)

tabela.configure(yscroll=scroll.set)

scroll.pack(side="right",fill="y")
tabela.pack(fill="both",expand=True)

# ------------------ PREENCHER CAMPOS AO CLICAR ------------------

def selecionar_produto(event):

    item = tabela.selection()

    if not item:
        return

    dados = tabela.item(item)["values"]

    entry_nome.delete(0,tk.END)
    entry_nome.insert(0,dados[1])

    entry_marca.delete(0,tk.END)
    entry_marca.insert(0,dados[2])

    entry_codigo.delete(0,tk.END)
    entry_codigo.insert(0,dados[3])

    entry_referencia.delete(0,tk.END)
    entry_referencia.insert(0,dados[4])

    entry_fornecedor.delete(0,tk.END)
    entry_fornecedor.insert(0,dados[5])

    entry_compra.delete(0,tk.END)
    entry_compra.insert(0,dados[6])

    entry_venda.delete(0,tk.END)
    entry_venda.insert(0,dados[7])

    entry_qtd.delete(0,tk.END)
    entry_qtd.insert(0,dados[8])

tabela.bind("<<TreeviewSelect>>",selecionar_produto)

# ------------------ FUNÇÕES ------------------

def carregar_produtos():

    tabela.delete(*tabela.get_children())

    resultados = sistema.buscar_produtos("")

    for produto in resultados:
        tabela.insert("",tk.END,values=produto[:9])

def deletar():

    item = tabela.selection()

    if not item:
        return

    id_produto = tabela.item(item)["values"][0]

    confirmar = messagebox.askyesno(
        "Confirmar",
        "Deseja realmente deletar este produto?"
    )

    if confirmar:

        sistema.deletar(id_produto)
        carregar_produtos()

def atualizar():

    item = tabela.selection()

    if not item:
        return

    id_produto = tabela.item(item)["values"][0]

    novos = (
        entry_nome.get(),
        entry_marca.get(),
        entry_codigo.get(),
        entry_referencia.get(),
        entry_fornecedor.get(),
        float(entry_compra.get()),
        float(entry_venda.get()),
        int(entry_qtd.get()),
        "",
        "2026-03-09",
        id_produto
    )

    sistema.atualizacao_produtos(novos)
    carregar_produtos()

# ------------------ BOTÕES ------------------

frame_botoes = tk.Frame(frame_centro,bg="#1f1f2e")
frame_botoes.pack(pady=10)

btn_atualizar = tk.Button(
    frame_botoes,
    text="✏ Atualizar",
    bg="#ffaa00",
    fg="white",
    width=15,
    command=atualizar
)

btn_deletar = tk.Button(
    frame_botoes,
    text="🗑 Deletar",
    bg="#ff4444",
    fg="white",
    width=15,
    command=deletar
)

btn_atualizar.pack(side="left",padx=15)
btn_deletar.pack(side="left",padx=15)

# =================================================
# RODAPÉ
# =================================================

rodape = tk.Label(
    root,
    text="Desenvolvido por Tiago Rodrigues da Silva",
    bg="#1f1f2e",
    fg="white"
)

rodape.pack(pady=6)

# ------------------

carregar_produtos()

root.mainloop()