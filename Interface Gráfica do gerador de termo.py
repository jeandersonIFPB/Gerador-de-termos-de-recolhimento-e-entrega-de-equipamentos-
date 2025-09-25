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

# Saving User Info
user_info_frame =tkinter.LabelFrame(frame)
user_info_frame.grid(row= 0, column=0, padx=20, pady=10)

termo =["Entrega", "Recolhimento"]
termo_label = tkinter.Label(user_info_frame, text="Tipo de termo")
termo_Spinbox = ttk.Spinbox(user_info_frame, values=termo,font=12)
termo_label.grid(row=0, column=0)
termo_Spinbox.grid(row=0, column=1)

clientes=["Biomexx","Laureano","HUNE","Hospital militar de área de recife"]
cliente_label = tkinter.Label(user_info_frame, text="Cliente")
cliente_spinbox = ttk.Spinbox(user_info_frame, values=clientes,font=12)
cliente_label.grid(row=1, column=0)
cliente_spinbox.grid(row=1, column=1)

n_equipamentos_label = tkinter.Label(user_info_frame, text="N° de Equipamentos")
n_equipamentos_spinbox = tkinter.Spinbox(user_info_frame, from_=1, to=4,font=12)
n_equipamentos_label.grid(row=2, column=0)
n_equipamentos_spinbox.grid(row=2, column=1)


for widget in user_info_frame.winfo_children():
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
