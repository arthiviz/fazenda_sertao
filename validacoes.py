# validacoes.py
import datetime

def ler_data(mensagem):
    while True:
        data_str = input(mensagem)
        
        # 1. Verifica se tem o tamanho correto e as barras nos lugares certos
        if len(data_str) == 10 and data_str[2] == '/' and data_str[5] == '/':
            partes = data_str.split('/')
            
            # 2. Verifica se são apenas números
            if partes[0].isdigit() and partes[1].isdigit() and partes[2].isdigit():
                dia = int(partes[0])
                mes = int(partes[1])
                ano = int(partes[2])
                
                # 3. Validação básica de limites do calendário
                if 1 <= mes <= 12 and 1 <= dia <= 31 and ano > 0:
                    
                    # 4. VALIDAÇÃO DE DATA PASSADA (Sem try/except)
                    hoje = datetime.date.today() # Pega a data atual do computador
                    
                    if ano < hoje.year:
                        print("❌ Erro: Não é possível agendar em um ano que já passou.")
                        continue
                    elif ano == hoje.year:
                        if mes < hoje.month:
                            print("❌ Erro: Não é possível agendar em um mês que já passou.")
                            continue
                        elif mes == hoje.month:
                            if dia < hoje.day:
                                print("❌ Erro: Não é possível agendar em um dia passado.")
                                continue
                    
                    # Se passou por todos os filtros, a data é válida e futura
                    return data_str
                    
        print("❌ Erro: Formato inválido ou data retroativa. Use DD/MM/AAAA (ex: 25/12/2026).")

def ler_hora(mensagem):
    while True:
        hora_str = input(mensagem)
        if len(hora_str) == 5 and hora_str[2] == ':':
            partes = hora_str.split(':')
            if partes[0].isdigit() and partes[1].isdigit():
                h = int(partes[0])
                m = int(partes[1])
                if 0 <= h <= 23 and 0 <= m <= 59:
                    return hora_str
        print("❌ Erro: Formato inválido. Use exatamente HH:MM (ex: 14:30).")