# main.py
import auth
import fazenda
import relatorios
import validacoes

def menu_adm():
    while True:
        print("\n=== MENU ADMINISTRADOR ===")
        print("1-Gerenciar Rebanho")
        print("2-Produção e Derivados")
        print("3-Dashboard Geral (Tabelas)")
        print("4-Visualizar Gráfico de Estoque (Plotly)")
        print("5-Histórico de Movimentações")
        print("6-Exportar Relatório para Excel (Pandas)") # <-- Nova opção adicionada aqui
        print("0-Logout")
        
        op_adm = input("Escolha: ")
        
        # ================= SUBMENU REBANHO =================
        if op_adm == '1':
            while True:
                print("\n=== REBANHO ===")
                print("1-Cadastrar")
                print("2-Listar")
                print("3-Editar")
                print("4-Remover")
                print("5-Buscar")
                print("0-Voltar")
                
                op = input("Escolha: ")
                
                if op == '1':
                    tipo = input("Tipo animal (Bovino, Caprino, etc): ")
                    id_animal = input("Identificação (Brinco/Número): ")
                    status = input("Status (lactação, engorda, venda): ")
                    fazenda.cadastrar_animal(id_animal, tipo, status)
                    print("✅ Animal cadastrado!")
                    
                elif op == '2':
                    if not fazenda.rebanho:
                        print("Nenhum animal cadastrado.")
                    else:
                        print("\n--- LISTA DE ANIMAIS ---")
                        for a in fazenda.rebanho:
                            print(f"ID: {a['id']} | Tipo: {a['tipo']} | Status: {a['status']}")
                            
                elif op == '3':
                    id_busca = input("ID do animal para editar: ")
                    novo_tipo = input("Novo tipo: ")
                    novo_status = input("Novo status: ")
                    if fazenda.editar_animal(id_busca, novo_tipo, novo_status):
                        print("✅ Animal atualizado!")
                    else:
                        print("❌ Animal não encontrado.")
                        
                elif op == '4':
                    id_busca = input("ID do animal para remover: ")
                    if fazenda.remover_animal(id_busca):
                        print("✅ Animal removido do sistema!")
                    else:
                        print("❌ Animal não encontrado.")
                        
                elif op == '5':
                    id_busca = input("ID para buscar: ")
                    animal = fazenda.buscar_animal(id_busca)
                    if animal:
                        print(f"\n✅ Encontrado -> ID: {animal['id']} | Tipo: {animal['tipo']} | Status: {animal['status']}")
                    else:
                        print("❌ Animal não encontrado.")
                        
                elif op == '0':
                    break

        # ================= SUBMENU PRODUÇÃO =================
        elif op_adm == '2':
            while True:
                print("\n=== PRODUÇÃO ===")
                print("1-Adicionar Produto (Leite/Derivados)")
                print("2-Listar Estoque Simples")
                print("0-Voltar")
                
                op = input("Escolha: ")
                
                if op == '1':
                    nome = input("Produto (Ex: Leite, Queijo Coalho): ")
                    qtd = float(input("Quantidade (Litros/Kg): "))
                    preco = float(input("Preço unitário: "))
                    fazenda.adicionar_produto(nome, qtd, preco)
                    print("✅ Produto adicionado ao estoque!")
                    
                elif op == '2':
                    if not fazenda.estoque:
                        print("Estoque vazio.")
                    else:
                        print("\n--- ESTOQUE ATUAL ---")
                        for chave, info in fazenda.estoque.items():
                            print(f"Item: {info['nome_exibicao']} | Qtd: {info['qtd']} | Preço: R${info['preco']:.2f}")
                            
                elif op == '0':
                    break
                    
        # ================= RELATÓRIOS E LOGOUT =================
        elif op_adm == '3':
            relatorios.gerar_dashboard(fazenda.rebanho, fazenda.estoque)
            
        elif op_adm == '4':
            relatorios.exibir_grafico_estoque(fazenda.estoque)
            
        elif op_adm == '5':
            print("\n--- HISTÓRICO DE MOVIMENTAÇÕES ---")
            if not fazenda.historico_movimentacao:
                print("Nenhuma movimentação registrada.")
            for mov in fazenda.historico_movimentacao:
                print(f"[{mov['data']}] {mov['acao'].upper()} | Item: {mov['item']} | Qtd: {mov['qtd']}")
                
        elif op_adm == '6':
            print("\n⚙️ Compilando dados do sistema e gerando planilhas...")
            # Agora a função aceita os dicionários de dados sem estourar o erro de tipo
            relatorios.exportar_dados_excel(fazenda.rebanho, fazenda.estoque, fazenda.historico_movimentacao)
            
        elif op_adm == '0':
            auth.fazer_logout()
            break

def menu_cliente():
    while True:
        print(f"\n=== MENU CLIENTE: {auth.usuario_logado['nome']} ===")
        print("1-Ver Produtos Disponíveis")
        print("2-Adicionar Produto ao Carrinho")
        print("3-Ver Meu Carrinho")
        print("4-Finalizar Compra")
        print("5-Agendar Retirada (Logística)")
        print("6-Ver Meus Agendamentos") # <-- NOVA OPÇÃO
        print("0-Logout")
        
        op = input("Escolha: ")
        email_usuario = auth.usuario_logado['email']
        
        if op == '1':
            relatorios.gerar_dashboard([], fazenda.estoque)
            
        elif op == '2':
            nome = input("Nome do produto: ")
            qtd = float(input("Quantidade que deseja adicionar: "))
            status = fazenda.adicionar_ao_carrinho(email_usuario, nome, qtd)
            
            if status == "sucesso":
                print("🛒✅ Produto adicionado ao carrinho!")
            elif status == "produto_nao_encontrado":
                print("❌ Produto não encontrado no catálogo.")
            elif status == "estoque_insuficiente":
                print("❌ A fazenda não tem essa quantidade em estoque no momento.")
                
        elif op == '3':
            itens, total = fazenda.obter_carrinho(email_usuario)
            print("\n--- MEU CARRINHO DE COMPRAS ---")
            if not itens:
                print("Seu carrinho está vazio no momento.")
            else:
                for item in itens:
                    print(f"Item: {item['nome']} | Qtd: {item['qtd']} | Unidade: R${item['preco_unitario']:.2f} | Subtotal: R${item['subtotal']:.2f}")
                print("-" * 35)
                print(f"💰 VALOR TOTAL DO CARRINHO: R${total:.2f}")
                
        elif op == '4':
            itens, total = fazenda.obter_carrinho(email_usuario)
            if not itens:
                print("❌ Seu carrinho está vazio. Adicione produtos antes de finalizar.")
            else:
                sucesso, valor_pago = fazenda.finalizar_compra_carrinho(email_usuario)
                if sucesso:
                    print(f"✅ Compra finalizada com sucesso! Valor total cobrado: R${valor_pago:.2f}")
                else:
                    print("❌ Erro ao finalizar a compra.")
                    
        elif op == '5':
            print("\n=== SISTEMA DE LOGÍSTICA E RETIRADA ===")
            relatorios.checar_clima_logistica()
            
            print("\n--- Informe os dados para a coleta da carga ---")
            cidade_destino = input("Cidade de destino/origem da transportadora: ")
            
            data = validacoes.ler_data("Data planejada da retirada (DD/MM/AAAA): ")
            hora = validacoes.ler_hora("Horário previsto para chegada (HH:MM): ")
            
            agenda = fazenda.agendar_retirada(email_usuario, data, hora, cidade_destino)
            print(f"\n✅ Retirada agendada com sucesso para a rota [Fazenda Sertão ➔ {cidade_destino}]!")
            relatorios.imprimir_recibo(auth.usuario_logado['nome'], agenda)
            
        elif op == '6': # <-- LÓGICA DA NOVA OPÇÃO
            print("\n--- MEUS AGENDAMENTOS DE RETIRADA ---")
            meus_agendamentos = fazenda.obter_agendamentos_usuario(email_usuario)
            
            if not meus_agendamentos:
                print("Você não possui nenhum agendamento registrado.")
            else:
                # O enumerate serve para criar uma listagem numerada (1., 2., 3...) bonitinha na tela
                for i, agenda in enumerate(meus_agendamentos, 1):
                    print(f"{i}. 📅 Data: {agenda['data']} | 🕒 Hora: {agenda['hora']} | 📍 Destino: {agenda['cidade']} | 🔄 Status: {agenda['status']}")
            print("-" * 40)
        elif op == '0':
            auth.fazer_logout()
            break

def main():
    # Cadastros prévios para facilitar testes
    auth.cadastrar("Admin", "admin", "123", "administrador")
    auth.cadastrar("Arthur", "arthur", "123", "cliente")
    fazenda.adicionar_produto("Leite", 50, 4.50)
    fazenda.adicionar_produto("Queijo Coalho", 20, 35.00)

    while True:
        print("\n================ FAZENDA SERTÃO ================")
        print("1- Fazer Login")
        print("2- Cadastrar Nova Conta")
        print("0- Sair")
        
        op = input("Opção: ")
        
        if op == '1':
            email = input("Email/Login: ")
            senha = input("Senha: ")
            if auth.fazer_login(email, senha):
                print(f"Login efetuado! Bem-vindo(a).")
                if auth.usuario_logado['tipo'] == 'administrador':
                    menu_adm()
                else:
                    menu_cliente()
            else:
                print("❌ Credenciais incorretas.")
                
        elif op == '2':
            nome = input("Nome: ")
            email = input("Email: ")
            senha = input("Senha: ")
            tipo = input("Tipo (1-ADM | 2-CLIENTE): ")
            tipo_str = 'administrador' if tipo == '1' else 'cliente'
            auth.cadastrar(nome, email, senha, tipo_str)
            print("✅ Conta criada!")
            
        elif op == '0':
            print("Encerrando...")
            break

if __name__ == "__main__":
    main()