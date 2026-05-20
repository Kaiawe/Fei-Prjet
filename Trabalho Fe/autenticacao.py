import plataforma

CodSecret = 123

def LoginADM():
    insertNomeADM = str(input("Insira seu nome de Admnistrador: ").strip())
    insertSenhaADM = str(input("Insira sua senha: ").strip())
    ADM_achado = False
    bdADM = open("admnistrador.txt", "r")
    for linha in bdADM:
        dadosADM = linha.strip().split(";")
        if len(dadosADM) == 2:
            ADMcerto, senhaADMcerto = dadosADM
            if ADMcerto == insertNomeADM and senhaADMcerto == insertSenhaADM:
                ADM_achado = True
                break
    bdADM.close()
    if ADM_achado:
        insertCodSecreto = int(input("Insira o codigo de acesso de Admnistrador: "))
        if insertCodSecreto == CodSecret:
            plataforma.acesso_liberado()
            plataforma.AposLoginAdmin(insertNomeADM)
            return True
        else:
            plataforma.acesso_negado()
            return False
    else:
        print("Usuario nao encontrado ou senha incorreta.")
        print()
        return False

def LoginUsuario():
    insertNomeUsu = str(input("Insira seu nome de Usuario: ").strip())
    insertSenhaUsu = str(input("Insira sua senha: ").strip())
    usuario_achado = False
    bdUsuario = open("usuario.txt", "r")
    for linha in bdUsuario:
        dadosUsu = linha.strip().split(";")
        if len(dadosUsu) == 2:
            Usucerto, senhaUsucerto = dadosUsu
            if Usucerto == insertNomeUsu and senhaUsucerto == insertSenhaUsu:
                usuario_achado = True
                break
    bdUsuario.close()
    if usuario_achado:
        plataforma.acesso_liberado()
        plataforma.AposLoginUsuario(insertNomeUsu)
        return True
    else:
        print()
        print("Usuario nao encontrado ou senha incorreta.")
        print()
        return False

def CadastroUsu():
    NovoNomeUsu = str(input("Insira seu nome de Usuario: ").strip())
    NovaSenhaUsu = str(input("Insira uma senha para sua conta: ").strip())
    if ";" in NovoNomeUsu or "|" in NovoNomeUsu:
        print("Erro: O nome de usuario nao pode conter caracteres invalidos")
        print()
        return False
    elif NovoNomeUsu == "" or NovaSenhaUsu == "":
        print("Digite um nome de usuario ou senha valido")
        print()
        return False
    else:
        usuariojaexiste = False
        bdUsuario = open("usuario.txt", "r")
        for linha in bdUsuario:
            dadosU = linha.strip().split(";")
            if len(dadosU) >= 1:
                if dadosU[0] == NovoNomeUsu:
                    usuariojaexiste = True
                    break
        bdUsuario.close()

    if usuariojaexiste:
        print("Este nome de usuario ja esta em uso, tente outro")
        print()
        return False
    else:
        bdUsuario = open("usuario.txt", "a")
        bdUsuario.write(f"{NovoNomeUsu};{NovaSenhaUsu}\n")
        bdUsuario.close()
        print("Cadastro concluido, voce pode logar agora mesmo.")
        print()
        return True

def CadastroADM():
    insertCodSecret = int(input("Insira o codigo ultra secreto da FEI: "))
    if insertCodSecret == CodSecret:
        print()
        print("Codigo Validado")
        print()
        NovoNomeADM = str(input("Insira seu nome de usuario: ").strip())
        NovaSenhaADM = str(input("Insira uma senha para sua conta: ").strip())
        if ";" in NovoNomeADM or "|" in NovoNomeADM:
            print("Erro: O nome de usuario nao pode conter caracteres invalidos")
            print()
            return False
        elif NovoNomeADM == "" or NovaSenhaADM == "":
            print("Digite um nome de usuario ou senha valido")
            return False
        else:
            ADMjaexiste = False
            bdADM = open("admnistrador.txt", "r")
            for linha in bdADM:
                dadosU = linha.strip().split(";")
                if len(dadosU) >= 1:
                    if dadosU[0] == NovoNomeADM:
                        ADMjaexiste = True
                        break
            bdADM.close()
            
            if ADMjaexiste:
                print("Este nome de usuario ja esta em uso, tente outro")
                print()
                return False
            else:
                bdADM = open("admnistrador.txt", "a")
                bdADM.write(f"{NovoNomeADM};{NovaSenhaADM}\n")
                bdADM.close()
                print("Cadastro concluido, voce pode logar agora mesmo.")
                print()
                return True
    else:
        plataforma.acesso_negado()
        return False