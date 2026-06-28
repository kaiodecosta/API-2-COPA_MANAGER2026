dados = ['Seleção', 'Jogador', 'Partida']

SEPARADOR = ';'

def montar_linha_txt(tipo, s):
    if tipo == 'seleção':
        valores = [
        str(s["id"]),
        s["nome"],
        s["confederacao"],
        s["grupo"],
        str(s["ranking_fifa"]),
        str(s["titulos"]),
        ]
        return SEPARADOR.join(valores) 
    elif tipo == 'jogador':
        valores = [
        str(s["id"]),
        s["nome"],
        str(s["selecao_id"]),
        s["posicao"],
        str(s["idade"]),
        str(s["gols"]),
        ]
        return SEPARADOR.join(valores) 
    elif tipo == 'partida':
        valores = [
        str(s["id"]),
        str(s["selecao_casa_id"]),
        str(s["selecao_fora_id"]),
        str(s["gols_casa"]),
        str(s["gols_fora"]),
        (s["fase"]),
        ]
        return SEPARADOR.join(valores)



def salvar_dados(arquivo, dados, tipo):
    arquivo = open(arquivo, "w", encoding="utf-8")
    for s in dados:
        linha = montar_linha_txt(tipo, s)
        arquivo.write(linha + "\n") 
    arquivo.close()
    


def montar_linha_arquivo(tipo, linha):
    if tipo == 'seleção':
        partes = linha.split(SEPARADOR) 
        selecao = {
        "id": int(partes[0]), 
        "nome": partes[1],
        "confederacao": partes[2],
        "grupo": partes[3],
        "ranking_fifa": int(partes[4]),
        "titulos": int(partes[5]),
        }
        return selecao
    elif tipo == 'jogador':
        partes = linha.split(SEPARADOR) 
        jogador = {
        "id": int(partes[0]), 
        "nome": partes[1],
        "selecao_id": int(partes[2]),
        "posicao": partes[3],
        "idade": int(partes[4]),
        "gols": int(partes[5]),
        }
        return jogador
    elif tipo == 'partida':
        partes = linha.split(SEPARADOR) 
        partida = {
        "id": int(partes[0]),
        "selecao_casa_id": int(partes[1]),
        "selecao_fora_id": int(partes[2]),
        "gols_casa": int(partes[3]),
        "gols_fora": int(partes[4]),
        "fase": partes[5],
        }
        return partida


def carregar_dados(caminho, tipo):
    dados = []
    try:
        arquivo = open(caminho, "r", encoding="utf-8")
        for linha in arquivo:
            linha = linha.strip() 
            if linha == "": 
                continue
            dados.append(montar_linha_arquivo(tipo, linha))
        arquivo.close()
    except FileNotFoundError:
        print("Arquivo ainda não existe.")
        
    return dados


def remover_dado(escolha):
    from selecoes import selecoes_dados, achar_nome_selecao
    from jogadores import jogadores_dados
    from partidas import partidas_dados
    from utils import checar_se_valido_v2
    if escolha.lower() == 'seleção':
        if len(selecoes_dados) == 0:
            print("Não existem seleções cadastradas para remover.")
            return
        for sel in selecoes_dados:
            print(f"ID: {sel['id']} | Nome: {sel['nome']}")
        print('\nDigite o ID da seleção que deseja remover:')
        id_remover = checar_se_valido_v2('> ', selecoes_dados, 'id')
        tem_jogadores = False
        for jog in jogadores_dados:
            if int(jog['selecao_id']) == int(id_remover):
                tem_jogadores = True
                break    
        tem_partidas = False
        for pt in partidas_dados:
            if int(pt['selecao_casa_id']) == int(id_remover) or int(pt['selecao_fora_id']) == int(id_remover):
                tem_partidas = True
                break
        if tem_jogadores or tem_partidas:
            print('\n[ERRO] Não é possível remover esta seleção!')
            if tem_jogadores: print('- Existem jogadores vinculados a ela.')
            if tem_partidas:   print('- Existem partidas registradas com ela.')
            return
        for sel in selecoes_dados[:]:
            if int(sel['id']) == int(id_remover):
                selecoes_dados.remove(sel)
                print('\n[OK] Seleção removida com sucesso da memória!')
                break
    elif escolha.lower() == 'jogador':
        if len(jogadores_dados) == 0:
            print("Não existem jogadores cadastrados para remover.")
            return 
        for jog in jogadores_dados:
            print(f"ID: {jog['id']} | Nome: {jog['nome']}")
        print('\nDigite o ID do jogador que deseja remover:')
        id_remover = checar_se_valido_v2('> ', jogadores_dados, 'id')
        for jog in jogadores_dados[:]:
            if int(jog['id']) == int(id_remover):
                jogadores_dados.remove(jog)
                print('\n[OK] Jogador removido com sucesso da memória!')
                break
    elif escolha.lower() == 'partida':
        if len(partidas_dados) == 0:
            print("Não existem partidas cadastradas para remover.")
            return
        for pt in partidas_dados:
            casa = achar_nome_selecao(pt['selecao_casa_id'])
            fora = achar_nome_selecao(pt['selecao_fora_id'])
            print(f"ID: {pt['id']} | {casa} {pt['gols_casa']} x {pt['gols_fora']} {fora}")
        print('\nDigite o ID da partida que deseja remover:')
        id_remover = checar_se_valido_v2('> ', partidas_dados, 'id')
        for pt in partidas_dados[:]:
            if int(pt['id']) == int(id_remover):
                partidas_dados.remove(pt)
                print('\n[OK] Partida removida com sucesso da memória!')
                break