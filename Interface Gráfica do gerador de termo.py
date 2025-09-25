import tkinter
from tkinter import ttk
from tkinter import messagebox
import tkinter.font as tkfont

# --- Início da Configuração da Janela Principal ---

# Cria a janela principal da aplicação.
window = tkinter.Tk()
# Define o título que aparecerá na barra de título da janela.
window.title("Gerador de termo de entrega e recolhimento")

# Cria um Frame principal que servirá como contêiner para outros widgets.
frame = tkinter.Frame(window)

# Configura a fonte padrão para todos os widgets da aplicação para um tamanho maior.
fonte_padrao = tkfont.nametofont("TkDefaultFont")
fonte_padrao.config(size=14)
# Adiciona o frame à janela, fazendo-o visível.
frame.pack()

# --- Seção de Informações do Usuário ---

# Cria um LabelFrame, que é um contêiner com uma borda e um título, para agrupar as informações do termo.
termo_info_frame =tkinter.LabelFrame(frame)
# Posiciona o LabelFrame na grade (grid) da janela.
termo_info_frame.grid(row= 0, column=0, padx=20, pady=10)

# Lista de opções para o tipo de termo (hardcoded, ou seja, definida diretamente no código).
termo =["Entrega", "Recolhimento"]
# Cria um rótulo (Label) para o seletor de tipo de termo.
termo_label = tkinter.Label(termo_info_frame, text="Tipo de termo")
# Cria um Spinbox (caixa de seleção com setas) para o usuário escolher o tipo de termo.
termo_Spinbox = ttk.Spinbox(termo_info_frame, values=termo,font=12)
# Posiciona o rótulo e o Spinbox na grade do 'termo_info_frame'.
termo_label.grid(row=0, column=0)
termo_Spinbox.grid(row=0, column=1)

# Lista de clientes (hardcoded). Na versão final, isso é lido de um arquivo CSV.
clientes=["Biomexx","Laureano","HUNE","Hospital militar de área de recife"]
# Cria o rótulo e o Spinbox para a seleção de clientes.
cliente_label = tkinter.Label(termo_info_frame, text="Cliente")
cliente_spinbox = ttk.Spinbox(termo_info_frame, values=clientes,font=12)
cliente_label.grid(row=1, column=0)
cliente_spinbox.grid(row=1, column=1)

# Cria o rótulo e o Spinbox para o usuário definir a quantidade de equipamentos.
n_equipamentos_label = tkinter.Label(termo_info_frame, text="N° de Equipamentos")
n_equipamentos_spinbox = tkinter.Spinbox(termo_info_frame, from_=1, to=4,font=12)
n_equipamentos_label.grid(row=2, column=0)
n_equipamentos_spinbox.grid(row=2, column=1)

# Loop para adicionar um espaçamento (padding) a todos os widgets dentro do 'termo_info_frame'.
for widget in termo_info_frame.winfo_children():
    widget.grid_configure(padx=10, pady=5)

# --- Função para Geração Dinâmica de Campos ---

def atualizar_campos_equipamento():
    """
    Limpa e recria os campos de entrada para os equipamentos
    com base no valor do n_equipamentos_spinbox.
    """
    # Limpa todos os widgets que estão dentro do frame de equipamentos
    for widget in equipamentos_frame.winfo_children():
        widget.destroy()

    try:
        # Pega a quantidade selecionada no Spinbox
        quantidade = int(n_equipamentos_spinbox.get())
    except ValueError:
        quantidade = 0

    # Cria um novo label e um novo entry para cada equipamento
    for i in range(quantidade):
        label = tkinter.Label(equipamentos_frame, text=f"Equipamento {i + 1}")
        label.grid(row=i, column=0, padx=10, pady=5, sticky="w")

        entry = tkinter.Entry(equipamentos_frame, font=12)
        entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")

# --- Seção de Equipamentos ---

# Cria um LabelFrame para agrupar os campos de entrada dos equipamentos.
equipamentos_frame =tkinter.LabelFrame(frame, text="Digite o (Patrimônio/N° de série) de cada equipamento")
equipamentos_frame.grid(row=2, column=0, padx=20, pady=20)
equipamentos_frame.columnconfigure(1, weight=1) # Faz a coluna dos 'Entry' se expandir

# --- Botão de Ação ---

# Cria o botão principal. A função que ele deveria chamar ('enter_data') está comentada.
# Isso significa que, no estado atual, o botão é visível mas não executa nenhuma ação ao ser clicado.
button = tkinter.Button(frame, text="Enter data")#, command= enter_data)
button.grid(row=3, column=0, sticky="news", padx=20, pady=10)

# --- Inicialização ---

# Conecta a função ao Spinbox para que seja chamada a cada mudança de valor
n_equipamentos_spinbox.config(command=atualizar_campos_equipamento)
atualizar_campos_equipamento() # Chama a função uma vez para inicializar a tela
 
# Inicia o loop de eventos da interface gráfica. Isso mantém a janela aberta,
# esperando por interações do usuário (cliques, digitação, etc.).
window.mainloop()
import tkinter
from tkinter import ttk
from tkinter import messagebox
import tkinter.font as tkfont

# 1. Configurar a fonte padrão


window = tkinter.Tk()
window.title("Gerador de termo de entrega e recolhimento")

frame = tkinter.Frame(window)

fonte_padrao = tkfont.nametofont("TkDefaultFont")
fonte_padrao.config(size=14)
frame.pack()

termo_info_frame =tkinter.LabelFrame(frame)
termo_info_frame.grid(row= 0, column=0, padx=20, pady=10)

termo =["Entrega", "Recolhimento"]
termo_label = tkinter.Label(termo_info_frame, text="Tipo de termo")
termo_Spinbox = ttk.Spinbox(termo_info_frame, values=termo,font=12)
termo_label.grid(row=0, column=0)
termo_Spinbox.grid(row=0, column=1)

clientes=["Biomexx","Laureano","HUNE","Hospital militar de área de recife"]
cliente_label = tkinter.Label(termo_info_frame, text="Cliente")
cliente_spinbox = ttk.Spinbox(termo_info_frame, values=clientes,font=12)
cliente_label.grid(row=1, column=0)
cliente_spinbox.grid(row=1, column=1)

n_equipamentos_label = tkinter.Label(termo_info_frame, text="N° de Equipamentos")
n_equipamentos_spinbox = tkinter.Spinbox(termo_info_frame, from_=1, to=4,font=12)
n_equipamentos_label.grid(row=2, column=0)
n_equipamentos_spinbox.grid(row=2, column=1)


for widget in termo_info_frame.winfo_children():
    widget.grid_configure(padx=10, pady=5)

equipamentos_frame =tkinter.LabelFrame(frame, text="Digite o (Patrimônio/N° de série) de cada equipamento")
equipamentos_frame.grid(row=2, column=0, padx=20, pady=20)

equipamento_1_label = tkinter.Label(equipamentos_frame, text="Equipamento 1")
equipamento_1_label.grid(row=1, column=0)
equipamento_1_entry = tkinter.Entry(equipamentos_frame,font=12)
equipamento_1_entry.grid(row=1, column=1)

equipamento_2_label = tkinter.Label(equipamentos_frame, text="Equipamento 2")
equipamento_2_label.grid(row=2, column=0)
equipamento_2_entry = tkinter.Entry(equipamentos_frame,font=12)
equipamento_2_entry.grid(row=2, column=1)

equipamento_2_label = tkinter.Label(equipamentos_frame, text="Equipamento 3")
equipamento_2_label.grid(row=3, column=0)
equipamento_2_entry = tkinter.Entry(equipamentos_frame,font=12)
equipamento_2_entry.grid(row=3, column=1)
    
equipamento_2_label = tkinter.Label(equipamentos_frame, text="Equipamento 4")
equipamento_2_label.grid(row=4, column=0)
equipamento_2_entry = tkinter.Entry(equipamentos_frame,font=12)
equipamento_2_entry.grid(row=4, column=1)

for widget in equipamentos_frame.winfo_children():
    widget.grid_configure(padx=10, pady=5)

# Button
button = tkinter.Button(frame, text="Enter data")#, command= enter_data)
button.grid(row=3, column=0, sticky="news", padx=20, pady=10)
 
window.mainloop()
