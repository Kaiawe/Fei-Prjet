import time

def acesso_liberado():
    print()
    print("Carregando")
    time.sleep(1)
    print(".")
    time.sleep(1)
    print(".")
    time.sleep(1)
    print(".")
    time.sleep(1)
    print()
    print("Acesso Liberado")
    print()

def acesso_negado():
    print()
    print("Carregando")
    time.sleep(1)
    print(".")
    time.sleep(1)
    print(".")
    time.sleep(1)
    print(".")
    time.sleep(1)
    print()
    print("Acesso Negado")
    print()

def AposLoginUsuario(usuarioLogado):
    while True:
        print("O que deseja fazer?")
        print()
        print("1 - Buscar filme por nome")
        print("2 - Curtir ou descurtir filmes")
        print("3 - Gerenciar listas de favoritos")
        print("4 - Sair do sistema")
        print()
        opcao = int(input())
        
        if opcao == 1:
            print()
            busca = input("Digite o nome do filme: ").strip().lower()
            achou = False
            bdFilmes = open("filmes.txt", "r")
            for linha in bdFilmes:
                dados = linha.strip().split("|")
                if len(dados) >= 9:
                    if busca in dados[0].lower():
                        print()
                        print("Titulo: " + dados[0])
                        print("Sinopse: " + dados[1])
                        print("Duracao: " + dados[2])
                        print("Atores: " + dados[3])
                        print("Diretor: " + dados[4])
                        print("Lancamento: " + dados[5])
                        print("Premios: " + dados[6])
                        print("Baseado em livro: " + dados[7])
                        print("Curtidas: " + dados[8])
                        print()
                        achou = True
            bdFilmes.close()
            if not achou:
                print("Nenhum filme encontrado.")
                print()
                
        elif opcao == 2:
            print()
            busca = input("Digite o nome exato do filme: ").strip()
            filmes = []
            achou = False
            ja_curtido = False
            ja_descurtido = False
            try:
                bdCurtidas = open("curtidas.txt", "r")
                for linha in bdCurtidas:
                    if f"{usuarioLogado}|{busca}" == linha.strip():
                        ja_curtido = True
                        break
                bdCurtidas.close()
            except:
                pass
            try:
                bdDescurtidas = open("descurtidas.txt", "r")
                for linha in bdDescurtidas:
                    if f"{usuarioLogado}|{busca}" == linha.strip():
                        ja_descurtido = True
                        break
                bdDescurtidas.close()
            except:
                pass
            
            bdFilmes = open("filmes.txt", "r")
            for linha in bdFilmes:
                dados = linha.strip().split("|")
                if len(dados) >= 9:
                    if dados[0] == busca:
                        achou = True
                        print("Curtidas atuais: " + dados[8])
                        print()
                        print("1 - Curtir")
                        print("2 - Descurtir")
                        print()
                        acao = int(input())
                        curtidas = int(dados[8])
                        if acao == 1:
                            if ja_curtido:
                                print("Voce ja curtiu esse filme")
                                print()
                            else:
                                curtidas = curtidas + 1
                                bdCurtidas = open("curtidas.txt", "a")
                                bdCurtidas.write(f"{usuarioLogado}|{busca}\n")
                                bdCurtidas.close()
                                if ja_descurtido:
                                    bdDescurtidas = open("descurtidas.txt", "r")
                                    linha_descurtidas = bdDescurtidas.readlines()
                                    bdDescurtidas.close()
                                    bdDescurtidas = open("descurtidas.txt", "w")
                                    for l_desc in linha_descurtidas:
                                        if l_desc.strip() != f"{usuarioLogado}|{busca}":
                                            bdDescurtidas.write(l_desc)
                                    bdDescurtidas.close()
                                print("Filme curtido!")
                        elif acao == 2:
                            if ja_descurtido:
                                print("Voce ja descurtiu esse filme")
                                print()
                            else:
                                if curtidas > 0:
                                    curtidas = curtidas - 1
                                bdDescurtidas = open("descurtidas.txt", "a")
                                bdDescurtidas.write(f"{usuarioLogado}|{busca}\n")
                                bdDescurtidas.close()
                                if ja_curtido:
                                    bdCurtidas = open("curtidas.txt", "r")
                                    linha_curtidas = bdCurtidas.readlines()
                                    bdCurtidas.close()
                                    bdCurtidas = open("curtidas.txt", "w")
                                    for l_curt in linha_curtidas:
                                        if l_curt.strip() != f"{usuarioLogado}|{busca}":
                                            bdCurtidas.write(l_curt)
                                    bdCurtidas.close()
                                print("Filme Descurtido!")
                        dados[8] = str(curtidas)
                filmes.append("|".join(dados) + "\n")
            bdFilmes.close()
            
            if achou:
                bdFilmes = open("filmes.txt", "w")
                for f in filmes:
                    bdFilmes.write(f)
                bdFilmes.close()
                print()
            else:
                print()
                print("Filme nao encontrado.")
                print()
                
        elif opcao == 3:
            print()
            gerenciarFavoritos(usuarioLogado)
            
        elif opcao == 4:
            print()
            break

def gerenciarFavoritos(usuarioLogado):
    while True:
        print()
        print("1 - Ver minhas listas")
        print("2 - Criar nova lista")
        print("3 - Adicionar filme na lista")
        print("4 - Remover filme da lista")
        print("5 - Excluir lista")
        print("6 - Voltar")
        print()
        opcao = int(input())
        
        if opcao == 1:
            bdFav = open("favoritos.txt", "r")
            for linha in bdFav:
                dados = linha.strip().split("|")
                if len(dados) >= 2:
                    if dados[0] == usuarioLogado:
                        print()
                        print("Lista: " + dados[1])
                        if len(dados) == 3 and dados[2] != "":
                            print("Filmes: " + dados[2])
                        else:
                            print("Filmes: Nenhum")
            bdFav.close()
            
        elif opcao == 2:
            print()
            nomeLista = input("Nome da nova lista: ").strip()
            bdFav = open("favoritos.txt", "r")
            lista_duplicada = False
            for linha in bdFav:
                if usuarioLogado in linha and nomeLista in linha:
                    lista_duplicada = True
                    break
            bdFav.close()
            if lista_duplicada:
                print()
                print(f"Ja existe uma lista chamada {nomeLista} para este perfil")
                print()
            else:
                bdFav = open("favoritos.txt", "a")
                bdFav.write(f"{usuarioLogado}|{nomeLista}|\n")
                bdFav.close()
                print("Lista criada com sucesso.")
                print()
            
        elif opcao == 3 or opcao == 4:
            print()
            nomeLista = input("Nome da lista: ").strip()
            nomeFilme = input("Nome exato do filme: ").strip()
            
            if opcao == 3:
                filme_existe = False
                bdFilmes = open("filmes.txt", "r")
                for linha in bdFilmes:
                    dadosFilme = linha.strip().split("|")
                    if len(dadosFilme) >= 9 and dadosFilme[0].lower() == nomeFilme.lower():
                        filme_existe = True
                        nomeFilme = dadosFilme[0]
                        break
                bdFilmes.close()
                
                if not filme_existe:
                    print("Erro: Este filme nao existe no catalogo do Feiflix.")
                    continue

            linhas = []
            achouLista = False
            bdFav = open("favoritos.txt", "r")
            for linha in bdFav:
                dados = linha.strip().split("|")
                if len(dados) >= 2 and dados[0] == usuarioLogado and dados[1] == nomeLista:
                    achouLista = True
                    filmes = []
                    if len(dados) == 3 and dados[2] != "":
                        filmes = dados[2].split(",")
                        
                    if opcao == 3:
                        if nomeFilme not in filmes:
                            filmes.append(nomeFilme)
                            print("Filme adicionado.")
                        else:
                            print("O filme ja esta na lista.")
                    elif opcao == 4:
                        if nomeFilme in filmes:
                            filmes.remove(nomeFilme)
                            print("Filme removido.")
                        else:
                            print("O filme nao esta na lista.")
                            
                    novaLinha = f"{dados[0]}|{dados[1]}|{','.join(filmes)}\n"
                    linhas.append(novaLinha)
                else:
                    linhas.append(linha)
            bdFav.close()
            
            if achouLista:
                bdFav = open("favoritos.txt", "w")
                for l in linhas:
                    bdFav.write(l)
                bdFav.close()
            else:
                print("Lista nao encontrada.")
            print()
            
        elif opcao == 5:
            nomeLista = input("Nome da lista para excluir: ").strip()
            linhas = []
            achouLista = False
            bdFav = open("favoritos.txt", "r")
            for linha in bdFav:
                dados = linha.strip().split("|")
                if len(dados) >= 2 and dados[0] == usuarioLogado and dados[1] == nomeLista:
                    achouLista = True
                else:
                    linhas.append(linha)
            bdFav.close()
            
            if achouLista:
                bdFav = open("favoritos.txt", "w")
                for l in linhas:
                    bdFav.write(l)
                bdFav.close()
                print("Lista excluida.")
            else:
                print("Lista nao encontrada.")
            print()
            
        elif opcao == 6:
            print()
            break

def AposLoginAdmin(adminLogado):
    while True:
        print()
        print("O que deseja fazer?")
        print()
        print("1 - Cadastrar novo video")
        print("2 - Excluir video")
        print("3 - Consultar usuarios")
        print("4 - Visualizar estatisticas do sistema")
        print("5 - Acessar plataforma como usuario")
        print("6 - Sair do sistema")
        print()
        opcao = int(input())
        
        if opcao == 1:
            nome = input("Titulo do Filme: ").strip()
            sinopse = input("Sinopse: ").strip()
            duracao = input("Duracao: ").strip()
            atores = input("3 Atores principais: ").strip()
            diretor = input("Diretor: ").strip()
            data = input("Ano e Mes de Lancamento: ").strip()
            premios = input("Premios: ").strip()
            baseado = input("Baseado em um livro: ").strip()
            bdFilmes = open("filmes.txt", "a")
            bdFilmes.write(f"{nome}|{sinopse}|{duracao}|{atores}|{diretor}|{data}|{premios}|{baseado}|0\n")
            bdFilmes.close()
            print("Video cadastrado.")
            print()
            
        elif opcao == 2:
            busca = input("Digite o Titulo exato do filme a ser excluido: ").strip().lower()
            filmes = []
            excluido = False
            bdFilmes = open("filmes.txt", "r")
            for linha in bdFilmes:
                dados = linha.strip().split("|")
                if len(dados) > 0 and dados[0].lower() == busca:
                    excluido = True
                else:
                    filmes.append(linha)
            bdFilmes.close()
            
            if excluido:
                bdFilmes = open("filmes.txt", "w")
                for f in filmes:
                    bdFilmes.write(f)
                bdFilmes.close()
                print("Video excluido com sucesso.")
            else:
                print("Video nao encontrado.")
            print()
            
        elif opcao == 3:
            print()
            print("Usuarios do sistema:")
            bdUsuario = open("usuario.txt", "r")
            for linha in bdUsuario:
                dados = linha.strip().split(";")
                if len(dados) >= 1:
                    print(dados[0])
            bdUsuario.close()
            print()
            
        elif opcao == 4:
            totUsu = 0
            bdUsuario = open("usuario.txt", "r")
            for linha in bdUsuario:
                totUsu = totUsu + 1
            bdUsuario.close()
            
            filmesEst = []
            bdFilmes = open("filmes.txt", "r")
            for linha in bdFilmes:
                dados = linha.strip().split("|")
                if len(dados) >= 9:
                    filmesEst.append([dados[0], int(dados[8])])
            bdFilmes.close()
            print()
            print("Total de usuarios: " + str(totUsu))
            print("Total de videos: " + str(len(filmesEst)))
            print("Top 5 videos mais curtidos:")
            
            filmesEst.sort(key=lambda x: x[1], reverse=True)
            
            limite = 5
            if len(filmesEst) < 5:
                limite = len(filmesEst)
                
            for i in range(limite):
                print(str(i+1) + " - " + filmesEst[i][0] + " com " + str(filmesEst[i][1]) + " curtidas")
            print()

        elif opcao == 5:
            AposLoginUsuario(adminLogado)
            
        elif opcao == 6:
            break