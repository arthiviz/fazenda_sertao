from datetime import datetime

rebanho = []
estoque = {}
historico_movimentacao = []
agendamentos = []
carrinhos = {}

def registrar_movimentacao(acao, item, qtd):
    mov = {
        'data': datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        'acao': acao,
        'item': item,
        'qtd': qtd
    }
    historico_movimentacao.append(mov)

def cadastrar_animal(id_animal, tipo, status):
    animal = {'id': id_animal, 'tipo': tipo, 'status': status}
    rebanho.append(animal)
    registrar_movimentacao("entrada animal", f"Animal {tipo} (ID:{id_animal})", 1)

def adicionar_produto(nome, qtd, preco):
    nome_key = nome.lower()
    if nome_key in estoque:
        estoque[nome_key]['qtd'] += qtd
        estoque[nome_key]['preco'] = preco
    else:
        estoque[nome_key] = {'nome_exibicao': nome, 'qtd': qtd, 'preco': preco}
    
    registrar_movimentacao("produção", nome, qtd)

def comprar_produto(email_cliente, nome_produto, qtd_desejada):
    nome_key = nome_produto.lower()
    if nome_key in estoque and estoque[nome_key]['qtd'] >= qtd_desejada:
        estoque[nome_key]['qtd'] -= qtd_desejada
        custo = qtd_desejada * estoque[nome_key]['preco']
        registrar_movimentacao("venda", nome_produto, qtd_desejada)
        return custo
    return -1

def agendar_retirada(email, data, hora, cidade):
    novo_agendamento = {
        'email': email,
        'data': data,
        'hora': hora,
        'cidade': cidade,
        'status': 'Pendente de Coleta'
    }
    agendamentos.append(novo_agendamento)
    return novo_agendamento

def obter_agendamentos_usuario(email):
    meus_agendamentos = []
    for agenda in agendamentos:
        if agenda['email'] == email:
            meus_agendamentos.append(agenda)
    return meus_agendamentos


def buscar_animal(id_busca):
    for animal in rebanho:
        if animal['id'] == id_busca:
            return animal
    return None

def editar_animal(id_busca, novo_tipo, novo_status):
    animal = buscar_animal(id_busca)
    if animal:
        animal['tipo'] = novo_tipo
        animal['status'] = novo_status
        registrar_movimentacao("edição", f"Animal ID:{id_busca}", 1)
        return True
    return False

def remover_animal(id_busca):
    animal = buscar_animal(id_busca)
    if animal:
        rebanho.remove(animal)
        registrar_movimentacao("remoção", f"Animal ID:{id_busca}", 1)
        return True
    return False


def adicionar_ao_carrinho(email, nome_produto, qtd):
    chave_produto = None
    for chave in estoque:
        if estoque[chave]['nome_exibicao'].lower() == nome_produto.lower():
            chave_produto = chave
            break
    
    if not chave_produto:
        return "produto_nao_encontrado"
        
    produto = estoque[chave_produto]
    
    if qtd > produto['qtd']:
        return "estoque_insuficiente"
        
    if email not in carrinhos:
        carrinhos[email] = []

    for item in carrinhos[email]:
        if item['nome'] == produto['nome_exibicao']:
            if item['qtd'] + qtd > produto['qtd']:
                return "estoque_insuficiente"
            item['qtd'] += qtd
            item['subtotal'] = item['qtd'] * produto['preco']
            return "sucesso"
            
    carrinhos[email].append({
        'nome': produto['nome_exibicao'],
        'chave': chave_produto, 
        'qtd': qtd,
        'preco_unitario': produto['preco'],
        'subtotal': qtd * produto['preco']
    })
    return "sucesso"

def obter_carrinho(email):
    if email not in carrinhos:
        return [], 0.0
    
    itens = carrinhos[email]
    
    total = 0.0
    for item in itens:
        total += item['subtotal']
        
    return itens, total

def finalizar_compra_carrinho(email):
    if email not in carrinhos or len(carrinhos[email]) == 0:
        return False, 0.0
        
    itens, total = obter_carrinho(email)
    
    for item in itens:
        chave = item['chave']
        estoque[chave]['qtd'] -= item['qtd']
        registrar_movimentacao("venda", item['nome'], item['qtd'])

    carrinhos[email] = []
    return True, total