def verificar_login(nome, senha):
    if nome == 'admin' and senha == 'admin':
        return True
    else:
        return False

nomeUsuario = input("Digite o nome: ")
senhaUsuario = input("Digite a senha: ")
verificar_login(nomeUsuario, senhaUsuario)


