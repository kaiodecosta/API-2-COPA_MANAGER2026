from utils import *
from persistencia import carregar_dados
from selecoes import selecoes_dados, achar_nome_selecao


jogadores_dados = carregar_dados('jogadores.txt', 'jogador')
posicoes = ['Goleiro', 'Zagueiro', 'Meio', 'Atacante']

def cadastrar_jogadores(jogadores):
    id = gerar_id(jogadores)
    listar(selecoes_dados, 'nome')
    print('Selecione o ID correspondente a seleção do jogador')
    selecao_id = checar_se_valido_v2('> ', selecoes_dados, 'id')
    selecao_nome = achar_nome_selecao(selecao_id)
    nome = input("Nome do jogador: ")
    print(f"Jogador '{nome}' vinculado ao ID da seleção '{selecao_nome}'")
    posicao = checar_se_valido('Posiçao do jogador(Goleiro/Zagueiro/Meio/Atacante): ', posicoes)
    idade = obter_numero('Idade do jogador: ')
    gols = obter_numero('Quantidade de gols feitos: ')
    
    novo_jogador = {
"id": (101 if len(jogadores) == 0 else id),
"nome": nome,
"selecao_id": selecao_id,
"posicao": posicao,
"idade": idade,
"gols": gols,
}
    
    jogadores.append(novo_jogador)
    limpar_tela()
    print(f"[OK] Jogador '{nome}' cadastrado e vinculado a seleção '{selecao_nome}'!")
    input('Pressione Enter para retornar ao menu')
    limpar_tela()
    
    
def tabela_jogadores(jogadores):
    console = Console()
    tabela = Table(title="⚽ Jogadores da Copa 2026", show_lines=True)
    tabela.add_column("ID", justify="center", style="cyan")
    tabela.add_column("Jogador", justify="center", style="bold")
    tabela.add_column("Seleção", justify="center")
    tabela.add_column("Posição", justify="center")
    tabela.add_column("Idade", justify="center", style="yellow")
    tabela.add_column("Gols", justify="center", style="green")
    for s in jogadores:
        tabela.add_row(str(s["id"]), s["nome"], achar_nome_selecao(s["selecao_id"]), s["posicao"], str(s["idade"]), str(s["gols"]))
    console.print(tabela)
    
    
def checar_estatisticas_jogadores(jogadores):
    limpar_tela()
    if len(jogadores) == 0:
        print("Não há jogadores cadastrados para gerar estatísticas.")
        return
    total_jogadores = len(jogadores)
    total_gols = sum(int(j['gols']) for j in jogadores)
    soma_idades = sum(int(j['idade']) for j in jogadores)
    media_idade = soma_idades / total_jogadores
    artilheiro = max(jogadores, key=lambda j: int(j['gols']))
    nome_selecao_artilheiro = achar_nome_selecao(artilheiro['selecao_id'])
    print(f'''
    - Total de jogadores: {total_jogadores}
    - Total de gols: {total_gols}
    - Média de idade: {media_idade:.1f} anos
    
    -> Artilheiro da Copa: {artilheiro['nome']} ({nome_selecao_artilheiro}) - {artilheiro['gols']} gols''')