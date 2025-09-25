import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import tkinter.font as tkfont
from datetime import datetime
from docx import Document
import csv
import locale

# Configuração da localização para datas em português
try:
    locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')
except locale.Error:
    locale.setlocale(locale.LC_TIME, 'Portuguese_Brazil')

# --- Funções de Lógica da Interface ---
# A lista que irá armazenar todas as caixas de entrada criadas
caixas_de_entrada = []
rotulos = []

def atualizar_entradas(*args):
    """
    Função que é chamada sempre que o valor da Spinbox de quantidade muda.
    """
    try:
        quantidade = int(valor_n_equipamentos.get())
    except ValueError:
        quantidade = 0
    
    for widget in caixas_de_entrada + rotulos:
        widget.destroy()
    
    caixas_de_entrada.clear()
    rotulos.clear()
    
    for i in range(quantidade):
        label = ttk.Label(equipamentos_frame, text=f"Equipamento {i + 1}", style="Custom.TLabel")
        label.grid(row=i + 1, column=0, padx=10, pady=5, sticky="w")
        rotulos.append(label)
    
        entrada = ttk.Entry(equipamentos_frame, font=("Helvetica", 12))
        entrada.grid(row=i + 1, column=1, padx=10, pady=5)
        caixas_de_entrada.append(entrada)

def enter_data():
    """
    Função chamada pelo botão para coletar dados e gerar o documento.
    """
    try:
        # 1. Coleta dos dados da interface
        termo = termo_Spinbox.get()
        nome_cliente = cliente_spinbox.get()
        quantidade_equipamentos = int(valor_n_equipamentos.get())
    
        # 2. Busca o CNPJ do cliente no arquivo CSV
        cnpj_cliente = ""
        with open('clientes.csv', 'r', encoding='utf-8') as arquivo:
            leitor_csv = csv.reader(arquivo)
            next(leitor_csv)
            for linha in leitor_csv:
                if linha[1] == nome_cliente:
                    cnpj_cliente = linha[2]
                    break
            
        if not cnpj_cliente:
            messagebox.showerror("Erro", "Cliente não encontrado no arquivo 'clientes.csv'.")
            return
            
        # 3. Coleta e busca os dados dos equipamentos
        equipamentos = []
        for entrada in caixas_de_entrada:
            pesquisa = entrada.get().strip()
            if not pesquisa:
                messagebox.showerror("Erro", "Por favor, preencha todos os campos de equipamento.")
                return

            encontrado = False
            with open('equipamentos.csv', 'r', encoding='utf-8') as arquivo:
                leitor_csv = csv.reader(arquivo)
                next(leitor_csv)
                for linha in leitor_csv:
                    if linha[3].split('/')[0] == pesquisa:
                        nome_equipamento = linha[1]
                        modelo_marca_list = linha[2].split('/')
                        patrimonio_numserie_list = linha[3].split('/')

                        modelo = modelo_marca_list[0]
                        marca = modelo_marca_list[1]
                        patrimonio = patrimonio_numserie_list[0]
                        numserie = patrimonio_numserie_list[1]
                        
                        equipamentos.append(f"Equipamento: {nome_equipamento}, Modelo: {modelo}, Marca: {marca}, Número de série: {numserie}, Tombamento: {patrimonio}.")
                        encontrado = True
                        break
            if not encontrado:
                 messagebox.showerror("Erro", f"Equipamento '{pesquisa}' não encontrado no arquivo 'equipamentos.csv'.")
                 return

        # 4. Geração do documento
        if termo == 'Entrega':
            document = Document('entrega.docx')
        elif termo == 'Recolhimento':
            document = Document('recolhimento.docx')
        else:
            messagebox.showerror("Erro", "Tipo de termo inválido.")
            return

        data_atual = datetime.now()
        j = 0
        for paragraph in document.paragraphs:
            if '1#' in paragraph.text:
                new_text = paragraph.text.replace('1#',nome_cliente)
                paragraph.text = new_text             
            if '2#' in paragraph.text:
                new_text = paragraph.text.replace('2#',cnpj_cliente)
                paragraph.text = new_text
                
            if '3#' in paragraph.text:
                new_text = paragraph.text.replace('3#',str(data_atual.day))
                paragraph.text = new_text
            if '4#' in paragraph.text:
                new_text = paragraph.text.replace('4#',data_atual.strftime("%B"))
                paragraph.text = new_text
            if '5#' in paragraph.text:
                new_text = paragraph.text.replace('5#',str(data_atual.year))
                paragraph.text = new_text
                
            if '*' in paragraph.text:
                if(j<(quantidade_equipamentos)):
                        new_text = paragraph.text.replace('*',equipamentos[j])
                        paragraph.text = new_text
                        paragraph.style = 'Estilo1'
                else:
                    paragraph.style = 'Normal'
                    new_text = paragraph.text.replace('*','')
                    paragraph.text = new_text
                j=j+1

        # 5. Salvar o documento
        if termo == 'Entrega':
            document.save(f'termo_de_entrega_{nome_cliente}_{data_atual.strftime("%d-%m-%Y")}.docx')
            #document.save(f'termo_de_entrega.docx')
            messagebox.showinfo("Sucesso", "Documento de entrega gerado com sucesso!")
        elif termo == 'Recolhimento':
            document.save(f'termo_de_recolhimento_{nome_cliente}_{data_atual.strftime("%d-%m-%Y")}.docx')
            #document.save(f'termo_de_recolhimento.docx')

            messagebox.showinfo("Sucesso", "Documento de recolhimento gerado com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

# --- Configuração da Interface (Código com melhorias visuais) ---
window = tk.Tk()
window.title("Gerador de termo de entrega e recolhimento")
window.configure(bg="#f0f0f0")  # Cor de fundo clara para a janela

# Estilização
style = ttk.Style()
style.theme_use("clam")  # Um tema mais moderno
style.configure("TFrame", background="#f0f0f0")
style.configure("TLabelFrame", background="#f0f0f0", relief="flat", borderwidth=2)
style.configure("TLabel", background="#f0f0f0", font=("Helvetica", 12))
style.configure("TButton", font=("Helvetica", 12, "bold"), foreground="white", background="#2a6d8c", relief="flat")
style.map("TButton", background=[("active", "#1e526b")])

fonte_padrao = tkfont.nametofont("TkDefaultFont")
fonte_padrao.config(size=12)

# Cor e fonte para o LabelFrame
style.configure("Custom.TLabelframe.Label", font=("Helvetica", 14, "bold"), foreground="#2a6d8c")
style.configure("Custom.TLabel", background="#DCDAD5", font=("Helvetica", 12))

frame = ttk.Frame(window, padding="20 20 20 20")
frame.pack(expand=True, fill="both")

user_info_frame = ttk.LabelFrame(frame, text="                     Informações do Termo", style="Custom.TLabelframe")
user_info_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

termo_label = ttk.Label(user_info_frame, text="Tipo de termo:", style="Custom.TLabel")
termo_Spinbox = ttk.Spinbox(user_info_frame, values=["Entrega", "Recolhimento"], font=("Helvetica", 12), state="readonly")
termo_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
termo_Spinbox.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

cliente_label = ttk.Label(user_info_frame, text="Cliente:", style="Custom.TLabel")
clientes = []
with open('clientes.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)
    clientes = [row[1] for row in reader]

cliente_spinbox = ttk.Spinbox(user_info_frame, values=clientes, font=("Helvetica", 12), state="readonly")
cliente_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
cliente_spinbox.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

n_equipamentos_label = ttk.Label(user_info_frame, text="N° de Equipamentos:", style="Custom.TLabel")
n_equipamentos_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")

valor_n_equipamentos = tk.StringVar(value=1)
n_equipamentos_spinbox = tk.Spinbox(user_info_frame, from_=1, to=4, font=("Helvetica", 12), textvariable=valor_n_equipamentos, state="readonly", width=5)
n_equipamentos_spinbox.grid(row=2, column=1, padx=5, pady=5, sticky="ew")
valor_n_equipamentos.trace('w', atualizar_entradas)

# Frame dos equipamentos
equipamentos_frame = ttk.LabelFrame(frame, text="   Digite o patrimônio de cada equipamento", style="Custom.TLabelframe")
equipamentos_frame.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
equipamentos_frame.columnconfigure(1, weight=1)

atualizar_entradas()

button = ttk.Button(frame, text="Gerar Documento", command=enter_data, style="TButton")
button.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
 
window.mainloop()
