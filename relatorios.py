import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def exportar_dados_excel(rebanho, estoque_produtos, historico_movimentacao):
    nome_arquivo = "Relatorio_Fazenda_Sertao.xlsx"
    
    # 1. Tratamento do Estoque (Suporta Dicionário ou Lista)
    dados_estoque = []
    
    # Se for dicionário (.items()), extraímos os valores internos
    if isinstance(estoque_produtos, dict):
        itens_estoque = estoque_produtos.values()
    else:
        itens_estoque = estoque_produtos

    for item in itens_estoque:
        if isinstance(item, dict):
            nome = item.get('nome_exibicao', 'N/A')
            qtd = item.get('qtd', 0.0)
            preco = item.get('preco', 0.0)
        else:
            nome = item[0]
            qtd = item[1]
            preco = item[2]
            
        dados_estoque.append({
            "Produto": nome,
            "Quantidade Disponível": qtd,
            "Preço Unitário": preco,
            "Valor Total em Estoque": qtd * preco
        })
        
    # 2. Tratamento do Rebanho (Suporta Dicionário ou Lista)
    dados_rebanho = []
    for animal in rebanho:
        if isinstance(animal, dict):
            id_an = animal.get('id', 'N/A')
            tipo_an = animal.get('tipo', 'N/A')
            status_an = animal.get('status', 'N/A')
        else:
            tipo_an = animal[0]
            id_an = animal[1]
            status_an = animal[2]
            
        dados_rebanho.append({
            "ID/Brinco": id_an,
            "Tipo de Animal": tipo_an,
            "Status de Manejo": status_an
        })

    # 3. Tratamento do Histórico de Movimentações
    dados_movimentacoes = []
    for mov in historico_movimentacao:
        if isinstance(mov, dict):
            dados_movimentacoes.append({
                "Data": mov.get('data', 'N/A'),
                "Operação": mov.get('acao', 'N/A').upper(),
                "Item/Produto": mov.get('item', 'N/A'),
                "Quantidade": mov.get('qtd', 0.0)
            })
        else:
            dados_movimentacoes.append({
                "Usuário/Cliente": mov[0],
                "Item Adquirido": mov[1],
                "Quantidade": mov[2],
                "Total Pago": mov[3]
            })

    # Gerando o arquivo Excel customizado com openpyxl
    with pd.ExcelWriter(nome_arquivo, engine='openpyxl') as writer:
        pd.DataFrame(dados_estoque).to_excel(writer, sheet_name="Estoque Atual", index=False)
        pd.DataFrame(dados_rebanho).to_excel(writer, sheet_name="Controle de Rebanho", index=False)
        pd.DataFrame(dados_movimentacoes).to_excel(writer, sheet_name="Histórico de Movimentações", index=False)
        
        wb = writer.book
        
        # Design institucional (Verde Agro)
        header_font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="2C4C3E", end_color="2C4C3E", fill_type="solid")
        data_font = Font(name="Segoe UI", size=10)
        border_cinza = Border(
            left=Side(style='thin', color='E0E0E0'), right=Side(style='thin', color='E0E0E0'),
            top=Side(style='thin', color='E0E0E0'), bottom=Side(style='thin', color='E0E0E0')
        )
        zebra_fill = PatternFill(start_color="F7F9F8", end_color="F7F9F8", fill_type="solid")

        for nome_aba in wb.sheetnames:
            ws = wb[nome_aba]
            ws.views.sheetView[0].showGridLines = True
            
            for col_idx in range(1, ws.max_column + 1):
                cell = ws.cell(row=1, column=col_idx)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = Alignment(horizontal="center", vertical="center")
            ws.row_dimensions[1].height = 26
            
            for row_idx in range(2, ws.max_row + 1):
                ws.row_dimensions[row_idx].height = 20
                is_even = (row_idx % 2 == 0)
                for col_idx in range(1, ws.max_column + 1):
                    cell = ws.cell(row=row_idx, column=col_idx)
                    cell.font = data_font
                    cell.border = border_cinza
                    if is_even:
                        cell.fill = zebra_fill
                        
                    nome_coluna = str(ws.cell(row=1, column=col_idx).value)
                    if "Preço" in nome_coluna or "Total" in nome_coluna or "Valor" in nome_coluna:
                        cell.number_format = 'R$#,##0.00'
                        cell.alignment = Alignment(horizontal="right")
                    elif "Quantidade" in nome_coluna:
                        cell.number_format = '#,##0.00'
                        cell.alignment = Alignment(horizontal="right")
                    elif "ID" in nome_coluna or "Data" in nome_coluna:
                        cell.alignment = Alignment(horizontal="center")
                    else:
                        cell.alignment = Alignment(horizontal="left")
            
            for col in ws.columns:
                max_len = max(len(str(cell.value or '')) for cell in col)
                col_letter = get_column_letter(col[0].column)
                ws.column_dimensions[col_letter].width = max(max_len + 4, 13)
                
    print(f"📊 Relatório gerado com sucesso sob o nome: '{nome_arquivo}'!")