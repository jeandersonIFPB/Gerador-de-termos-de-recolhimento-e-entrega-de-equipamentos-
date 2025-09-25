from datetime import datetime
from docx import Document
import csv
import locale
equipamentos=['','','','']

try:
    locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')
except locale.Error:
    locale.setlocale(locale.LC_TIME, 'Portuguese_Brazil')

while(1):
    quantidade_equipamentos=0
    termo=input("Escolha o tipo de termo que deseja, digite 1 para Entrega e 2 para Recolhimento: ")

    
    quantidade_equipamentos=int(input("Digite a quantidade de equipamentos que serão recolhidos ou entregues: "))
    for i in range(quantidade_equipamentos):
         with open('equipamentos.csv', 'r', encoding='utf-8') as arquivo:
            leitor_csv = csv.reader(arquivo)
            next(leitor_csv)  # pula a primeira linha (cabeçalho)              
            pesquisa=input("Digite os dados do equipamento "+str(i+1)+" escolhido no seguinte formato Patrimônio/N°Série: ")
            for linha in leitor_csv:
                if linha[3] == pesquisa:
                    print(linha[1:4])
                    print()
                    nome_equipamento = ''.join(linha[1:2]) 
                    modelo_marca_str = ''.join(linha[2:3]) 
                    patrimonio_numserie_str = ''.join(linha[3:4])
                
                    modelo_marca_list= modelo_marca_str.split('/')
                    patrimonio_numserie_list = patrimonio_numserie_str.split('/')

                    modelo=''.join(modelo_marca_list[0])
                    marca=''.join(modelo_marca_list[1])
                    
                    patrimonio=''.join(patrimonio_numserie_list[0])
                    numserie=''.join(patrimonio_numserie_list[1])
            equipamentos[i]=("Equipamento: "+nome_equipamento+", Modelo: "+modelo+", Marca: "+marca+", Número de série: " +numserie+", Tombamento: "+patrimonio+".")
    
    with open('clientes.csv', 'r', encoding='utf-8') as arquivo:
         leitor_csv = csv.reader(arquivo)
         next(leitor_csv)  # pula a primeira linha (cabeçalho)
         print("Digite o número do cliente desejado de acordo com a lista abaixo ")         
         for linha in leitor_csv:
             print(linha)
    with open('clientes.csv', 'r', encoding='utf-8') as arquivo:
         leitor_csv = csv.reader(arquivo)
         next(leitor_csv)  # pula a primeira linha (cabeçalho)    
         numero_cliente=input()
         for linha in leitor_csv:
             if linha[0] == numero_cliente:
                print(linha[0:2])
                nome_cliente = ''.join(linha[1:2]) 
                cnpj_cliente = ''.join(linha[2:3])       
         
    document = Document()
    if(termo=='1'):document = Document('entrega.docx')
    if(termo=='2'):document = Document('recolhimento.docx')
    data_atual=datetime.now()
    j=0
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
                            
    if(termo=='1'):
        document.save('termo_de_entrega.docx')
        print("documento de entrega Pronto!")
    if(termo=='2'):
        document.save('termo_de_recolhimento.docx')
        print("documento de recolhimento Pronto!")

                
