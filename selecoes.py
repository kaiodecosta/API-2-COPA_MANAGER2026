from utils import *
from persistencia import carregar_dados


selecoes_dados = carregar_dados('selecoes.txt', 'seleção')
grupos = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']
confederacoes = ['CONMEBOL', 'UEFA', 'CONCACAF', 'CAF', 'AFC', 'OFC']

def cadastrar_selecao(selecoes):
    id = gerar_id(selecoes)
    nome = input("Nome da seleção: ")
    confederacao = checar_se_valido("Confederação: ", confederacoes)
    grupo = checar_se_valido("Grupo: ", grupos)
    ranking = obter_numero("Ranking FIFA: ")
    titulos = obter_numero("Quantidade de títulos: ")
    
    nova_selecao = {
        "id": id,
        "nome": nome,
        "confederacao": confederacao,
        "grupo": grupo,
        "ranking_fifa": ranking,
        "titulos": titulos
    }
    
    selecoes.append(nova_selecao)
    limpar_tela()
    print(f"[OK] Seleção '{nome}' cadastrada com sucesso!")
    input('Pressione Enter para retornar ao menu')
    limpar_tela()
    
def achar_nome_selecao(id):
        for sel in selecoes_dados:
            if int(sel['id']) == int(id):
                return sel['nome']
    
    
def tabela_selecoes(selecoes):
    console = Console()
    tabela = Table(title="🏆 Seleções da Copa 2026",show_lines=True)
    tabela.add_column("ID", justify="center", style="cyan")
    tabela.add_column("Seleção", justify="center", style="bold")
    tabela.add_column("Grupo", justify="center")
    tabela.add_column("Ranking FIFA", justify="center", style="green")
    tabela.add_column("Títulos", justify="center", style="yellow")
    for s in selecoes:
        tabela.add_row(str(s["id"]), s["nome"], s["grupo"], str(s["ranking_fifa"]), str(s["titulos"]))
    console.print(tabela)
    
def checar_estatisticas_selecao(id_selecao):
    limpar_tela()
    selecao_atual = ''
    for sel in selecoes_dados:
        if int(sel['id']) == int(id_selecao):
            selecao_atual = sel
            break
    from jogadores import jogadores_dados
    jogadores_da_selecao = []
    for jogador in jogadores_dados:
        if int(jogador['selecao_id']) == int(id_selecao):
            jogadores_da_selecao.append(jogador)

    total_jogadores = len(jogadores_da_selecao)
    if total_jogadores == 0:
        print(f'''Seleção: {selecao_atual['nome']}
        - Total de jogadores: 0
        - Total de gols do elenco: 0
        - Média de idade: 0.0 anos
        - Atacantes com +2 gols: Nenhum jogador cadastrado''')
        return

    total_gols = sum(int(j['gols']) for j in jogadores_da_selecao)
    soma_idades = sum(int(j['idade']) for j in jogadores_da_selecao)
    media_idade = soma_idades / total_jogadores
    atacantes_filtrados = []
    for jogador in jogadores_da_selecao:
        if jogador['posicao'].lower() == 'atacante' and int(jogador['gols']) >= 2:
            atacantes_filtrados.append(jogador['nome'])
    if len(atacantes_filtrados) == 0:
        lista_atacantes = 'Nenhum'
    else:
        lista_atacantes = ", ".join(atacantes_filtrados)
        
    print(f'''Seleção: {selecao_atual['nome']}
    - Total de jogadores: {total_jogadores}
    - Total de gols do elenco: {total_gols}
    - Média de idade: {media_idade:.1f} anos
    - Atacantes com +2 gols: {lista_atacantes}''')