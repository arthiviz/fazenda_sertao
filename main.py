cont = -1
users = []
logado = False

rebanho = []
estoqueProdutos = []
agendamentos = []   

while cont != 0:
    print("================LOGIN================")
    print("1-Fazer login")
    print("2-Cadastrar")
    print("0-Sair")

    cont = int(input("Selecione uma opção válida: "))

    # LOGIN
    if cont == 1:
        emailUser = input("Digite seu login: ")
        senhaUser = input("Digite sua senha: ")

        encontrado = False

        for user in users:
            if emailUser == user[1] and senhaUser == user[2]:
                print("Login efetuado com sucesso!")
                logado = True
                encontrado = True

                # ================= ADM =================
                if user[3] == "administrador":
                    while logado:
                        print("\n=== MENU ADMINISTRADOR ===")
                        print("1-Gerenciar Rebanho")
                        print("2-Produção e Derivados")
                        print("3-Relatórios")
                        print("4-Logout")

                        opAdm = int(input("Escolha: "))

                        # REBANHO
                        if opAdm == 1:
                            print("\n=== REBANHO ===")
                            print("1-Cadastrar")
                            print("2-Listar")
                            print("3-Editar")
                            print("4-Remover")
                            print("5-Buscar")

                            op = int(input("Escolha: "))

                            if op == 1:
                                tipo = input("Tipo animal: ")
                                idAnimal = input("Identificação: ")
                                status = input("Status: ")

                                rebanho.append([tipo, idAnimal, status])
                                print("Animal cadastrado!")

                            elif op == 2:
                                for animal in rebanho:
                                    print(animal)

                            elif op == 3:
                                idBusca = input("ID do animal: ")
                                for animal in rebanho:
                                    if animal[1] == idBusca:
                                        animal[0] = input("Novo tipo: ")
                                        animal[2] = input("Novo status: ")
                                        print("Atualizado!")

                            elif op == 4:
                                idBusca = input("ID do animal: ")
                                for animal in rebanho:
                                    if animal[1] == idBusca:
                                        rebanho.remove(animal)
                                        print("Removido!")

                            elif op == 5:
                                idBusca = input("ID: ")
                                for animal in rebanho:
                                    if animal[1] == idBusca:
                                        print(animal)

                        # PRODUÇÃO
                        elif opAdm == 2:
                            print("\n=== PRODUÇÃO ===")
                            print("1-Registrar leite")
                            print("2-Adicionar produto")
                            print("3-Listar estoque")

                            op = int(input("Escolha: "))

                            if op == 1:
                                litros = float(input("Litros produzidos: "))
                                estoqueProdutos.append(["leite", litros, 0])
                                print("Leite registrado!")

                            elif op == 2:
                                nome = input("Produto: ")
                                qtd = float(input("Quantidade (kg): "))
                                valor = float(input("Preço: "))

                                estoqueProdutos.append([nome, qtd, valor])
                                print("Produto adicionado!")

                            elif op == 3:
                                for p in estoqueProdutos:
                                    print(p)

                        # RELATÓRIO (TEMA LIVRE)
                        elif opAdm == 3:
                            print("Total de animais:", len(rebanho))
                            print("Total de produtos:", len(estoqueProdutos))

                        elif opAdm == 4:
                            logado = False

                # ================= CLIENTE =================
                else:
                    while logado:
                        print("\n=== MENU CLIENTE ===")
                        print("1-Ver estoque")
                        print("2-Comprar")
                        print("3-Agendar retirada")
                        print("4-Meus agendamentos")
                        print("5-Logout")

                        op = int(input("Escolha: "))

                        if op == 1:
                            for p in estoqueProdutos:
                                print(p)

                        elif op == 2:
                            nome = input("Produto: ")
                            qtdCompra = float(input("Quantidade: "))

                            for p in estoqueProdutos:
                                if p[0] == nome and p[1] >= qtdCompra:
                                    p[1] -= qtdCompra
                                    print("Compra realizada!")
                                else:
                                    print("Produto indisponível")

                        elif op == 3:
                            data = input("Data: ")
                            hora = input("Hora: ")
                            agendamentos.append([user[1], data, hora])
                            print("Agendado!")

                        elif op == 4:
                            for ag in agendamentos:
                                if ag[0] == user[1]:
                                    print(ag)

                        elif op == 5:
                            logado = False

        if not encontrado:
            print("Login ou senha incorretos!")

    # CADASTRO
    elif cont == 2:
        print("=== CADASTRO ===")
        nome = input("Nome: ")
        email = input("Email: ")

        senha = ""
        conf = "1"

        while senha != conf:
            senha = input("Senha: ")
            conf = input("Confirmar senha: ")
            if senha != conf:
                print("Senhas diferentes!")

        tipo = 0
        while tipo != 1 and tipo != 2:
            tipo = int(input("1-ADM 2-CLIENTE: "))

        if tipo == 1:
            tipo = "administrador"
        else:
            tipo = "cliente"

        users.append([nome, email, senha, tipo])
        print("Cadastro realizado!")

print("Sistema encerrado!")