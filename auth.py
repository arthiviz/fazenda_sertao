    # auth.py
usuarios = []
usuario_logado = None

def cadastrar(nome, email, senha, tipo_conta):
    novo_user = {
        'nome': nome,
        'email': email,
        'senha': senha,
        'tipo': tipo_conta
    }
    usuarios.append(novo_user)
    return True

def fazer_login(email, senha):
    global usuario_logado
    for user in usuarios:
        if user['email'] == email and user['senha'] == senha:
            usuario_logado = user
            return True
    return False

def fazer_logout():
    global usuario_logado
    usuario_logado = None