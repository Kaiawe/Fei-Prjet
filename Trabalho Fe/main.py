import autenticacao

try:
    open("usuario.txt", "a").close()
    open("admnistrador.txt", "a").close()
    open("filmes.txt", "a").close()
    open("favoritos.txt", "a").close()
except:
    pass

def apresentacao():
    while True:
        print("Boas vindas ao servico de streaming de filmes da FEI")
        print()
        print("1 - Entrar com Login")
        print("2 - Cadastrar-se")
        print("3 - Sair")
        print()
        numApresentacao = int(input())
        if numApresentacao == 1:
            execLogin()
        elif numApresentacao == 2:
            execCadastro()
        elif numApresentacao == 3:
            break
        else:
            print()
            print("O numero digitado nao possui uma funcao atrelada.")
            print()

def execLogin():
    print()
    print("Deseja logar com que tipo de conta?")
    print()
    print("1 - Login de Admnistrador")
    print("2 - Login de Usuario")
    print("3 - Voltar")
    print()
    numLogin = int(input())
    if numLogin == 1:
        print()
        autenticacao.LoginADM()
    elif numLogin == 2:
        print()
        autenticacao.LoginUsuario()

def execCadastro():
    print()
    print("Deseja se cadastrar como um novo ADM ou Usuario?")
    print()
    print("1 - Novo Usuario")
    print("2 - Novo Admnistrador")
    print("3 - Voltar")
    print()
    numCadastro = int(input())
    if numCadastro == 1:
        print()
        while not autenticacao.CadastroUsu():
            pass
    elif numCadastro == 2:
        print()
        while not autenticacao.CadastroADM():
            pass

if __name__ == "__main__":
    apresentacao()