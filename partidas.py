from utils import *
from persistencia import carregar_dados
from selecoes import selecoes_dados, achar_nome_selecao

partidas_dados = carregar_dados('partidas.txt', 'partida')
fases = ['Grupos', 'Eliminatorias']

def cadastrar_partida(partidas):
    id = gerar_id(partidas)
    listar(selecoes_dados, 'nome')
    selecao_casa = checar_se_valido_v2('ID da seleção de casa: ', selecoes_dados, 'id')
    nome_casa = achar_nome_selecao(selecao_casa)
    gols_casa = obter_numero('Quantidade de gols: ')
    for sel in selecoes_dados:
        if int(sel['id']) == int(selecao_casa):
            print(f'{sel['id']} > (Seleção já selecionada!)')
        else:
            print(f'{sel['id']} > {sel['nome']}') 
    while True: 
        selecao_fora = checar_se_valido_v2('ID da seleção de fora: ', selecoes_dados, 'id')
        if selecao_fora == selecao_casa:
            print('Essa seleção já foi selecionada, faça outra escolha.')
        else:
            break
    nome_fora = achar_nome_selecao(selecao_fora)
    gols_fora = obter_numero('Quantidade de gols: ')
    fase = checar_se_valido('Em que fase esse jogo ocorreu?(Grupos/Eliminatórias): ', fases)
    
    nova_partida = {
        "id": (5001 if len(partidas) == 0 else id),
        "selecao_casa_id": selecao_casa,
        "selecao_fora_id": selecao_fora,
        "gols_casa": gols_casa,
        "gols_fora": gols_fora,
        "fase": fase
    }
    
    partidas.append(nova_partida)
    limpar_tela()
    print(f"[OK] partida entre '{nome_casa}' e '{nome_fora}' foi cadastrada com sucesso!")
    input('Pressione Enter para retornar ao menu')
    limpar_tela()


def tabela_partidas(partidas):
    console = Console()
    tabela = Table(title="🥅 Partidas da Copa 2026", show_lines=True)
    tabela.add_column("ID", justify="center", style="cyan")
    tabela.add_column("Seleção de casa", justify="center", style="bold")
    tabela.add_column("Seleção de fora", justify="center", style="bold")
    tabela.add_column("Gols de casa", justify="center", style="yellow")
    tabela.add_column("Gols de fora", justify="center", style="yellow")
    tabela.add_column("Fase", justify="center", style="yellow")
    for s in partidas:
        nome_casa = achar_nome_selecao(s['selecao_casa_id'])
        nome_fora = achar_nome_selecao(s['selecao_fora_id'])
        tabela.add_row(str(s['id']), nome_casa, nome_fora, str(s['gols_casa']), str(s['gols_fora']), s['fase'])
    console.print(tabela)
    

def tabela_classificacao(grupo):
    selecoes_do_grupo = filtro(selecoes_dados, grupo, 'grupo')
    if len(selecoes_do_grupo) == 0:
        print(f'Nenhuma seleção foi cadastrada no grupo {grupo.upper()}.')
        return
    
    tabela_grupo = []
    for sel in selecoes_do_grupo:
        tabela_grupo.append({
                'id': sel['id'],
                'nome': sel['nome'],
                'pontos': 0,
                'vitorias': 0,
                'derrotas': 0,
                'empates': 0,
                'GP': 0,
                'GC': 0,
                'SG': 0
                })
    
    for pt in partidas_dados:
        if pt['fase'].lower() == 'grupos':
            time_casa = ''
            time_fora = ''
            for sel in tabela_grupo:
                if int(sel['id']) == int(pt['selecao_casa_id']):
                    time_casa = sel
                if int(sel['id']) == int(pt['selecao_fora_id']):
                    time_fora = sel
                    
            if time_casa != '' and time_fora != '':
                
                gols_casa = int(pt['gols_casa'])
                gols_fora = int(pt['gols_fora'])  
                    
                time_casa['GP'] += gols_casa
                time_casa['GC'] += gols_fora
                time_fora['GP'] += gols_fora
                time_fora['GC'] += gols_casa
                if gols_casa > gols_fora:
                    time_casa['pontos'] += 3
                    time_casa['vitorias'] += 1
                    time_fora['derrotas'] += 1
                elif gols_fora > gols_casa:
                    time_fora['pontos'] += 3
                    time_fora['vitorias'] += 1
                    time_casa['derrotas'] += 1
                else:
                    time_casa['pontos'] += 1
                    time_fora['pontos'] += 1
                    time_casa['empates'] += 1
                    time_fora['empates'] += 1
            
    for sel in tabela_grupo:
        sel['SG'] = sel['GP'] - sel['GC']
    def criterio_classificacao(item):
        return (item['pontos'], item['SG'], item['GP'])
    
    tabela_ordenada = sorted(tabela_grupo, key=criterio_classificacao, reverse=True)
    tabela('classificacao', tabela_ordenada)