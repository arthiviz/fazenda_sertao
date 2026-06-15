from fpdf import FPDF
import plotly.express as px

def gerar_dashboard(rebanho, estoque):
    print("\n================ DASHBOARD GERAL ================")
    
    print("\n--- SITUAÇÃO DO ESTOQUE ---")
    if not estoque:
        print("Estoque vazio.")
    else:
        print(f"{'Produto':<20} | {'Quantidade':<12} | {'Preço':<10}")
        print("-" * 50)
        for item in estoque.values():
            print(f"{item['nome_exibicao']:<20} | {item['qtd']:<12} | R${item['preco']:.2f}")
            
    print("\n--- SITUAÇÃO DO REBANHO ---")
    if not rebanho:
        print("Nenhum animal cadastrado.")
    else:
        print(f"{'ID/Brinco':<12} | {'Tipo':<15} | {'Status':<15}")
        print("-" * 48)
        for animal in rebanho:
            print(f"{animal['id']:<12} | {animal['tipo']:<15} | {animal['status']:<15}")
    print("=================================================")

def exibir_grafico_estoque(estoque):
    if not estoque:
        print("O estoque está vazio. Não há dados para o gráfico.")
        return
        
    nomes = []
    quantidades = []
    
    for item in estoque.values():
        nomes.append(item['nome_exibicao'])
        quantidades.append(item['qtd'])
        
    fig = px.bar(x=nomes, y=quantidades, title="Quantidade de Produtos em Estoque", labels={'x': 'Produto', 'y': 'Quantidade'})
    fig.show()

def exportar_dados_pdf(rebanho, estoque, historico_movimentacao):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    pdf.cell(200, 10, txt="RELATORIO GERAL - FAZENDA SERTAO", ln=1, align="C")
    pdf.ln(10)
    
    pdf.cell(200, 10, txt="1. ESTOQUE ATUAL", ln=1)
    for item in estoque.values():
        texto_item = f"- {item['nome_exibicao']} | Qtd: {item['qtd']} | Preco: R${item['preco']:.2f}"
        pdf.cell(200, 8, txt=texto_item, ln=1)
        
    pdf.ln(10)
    
    pdf.cell(200, 10, txt="2. CONTROLE DE REBANHO", ln=1)
    for animal in rebanho:
        texto_animal = f"- ID: {animal['id']} | Tipo: {animal['tipo']} | Status: {animal['status']}"
        pdf.cell(200, 8, txt=texto_animal, ln=1)
        
    pdf.ln(10)
    
    pdf.cell(200, 10, txt="3. HISTORICO DE MOVIMENTACOES", ln=1)
    for mov in historico_movimentacao:
        texto_mov = f"- [{mov['data']}] {mov['acao'].upper()} | Item: {mov['item']} | Qtd: {mov['qtd']}"
        pdf.cell(200, 8, txt=texto_mov, ln=1)
        
    pdf.output("Relatorio_Fazenda_Sertao.pdf")
    print("Relatório em PDF gerado com sucesso sob o nome 'Relatorio_Fazenda_Sertao.pdf'!")


def imprimir_recibo(nome_usuario, dados_agenda):
    print("\n================ RECIBO DE AGENDAMENTO ================")
    print(f"Cliente: {nome_usuario}")
    print(f"Rota: Fazenda Sertão ➔ {dados_agenda['cidade']}")
    print(f"Data: {dados_agenda['data']} | Horário: {dados_agenda['hora']}")
    print(f"Status do Agendamento: {dados_agenda['status']}")
    print("=======================================================")