import os
from rich.console import Console
from rich.table import Table

def limpar_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
        
def faixa(num, min, max):
    while True:
        numero = obter_numero(num)
        limpar_tela()
        if min <= numero <= max:
            return numero
        else:
            print(f'Esse número não é uma opção, insira um número entre {min} e {max}')
        
def obter_numero(a:str):
    while True:
        try:
            return int(input(a))
        except:
            print('Por favor insira um número.')
        

def gerar_id(dados):
    if len(list(dados)) == 0:
        return 1
    maior_id = 0
    for id in dados:
        if id["id"] > maior_id:
            maior_id = id["id"]
    return maior_id + 1


def ordenar_por_atributo(lista, atributo, decrescente=False):
    def pegar(item): 
        return item[atributo]
    return sorted(lista, key=pegar, reverse=decrescente)
    

def checar_se_atributos_validos(tipo, atributo):
    if tipo == 'seleção':
        atributos_validos = ['nome', 'titulos', 'ranking_fifa']
        while True:
            escrito = input(atributo).lower().strip()
            if escrito in atributos_validos:
                return escrito
            else:
                limpar_tela()
                print('Você digitou de forma incoreta, tente novamente: ')
    elif tipo == 'jogador':
        atributos_validos = ['nome', 'idade', 'gols']
        while True:
            escrito = input(atributo).lower().strip()
            if escrito in atributos_validos:
                return escrito
            else:
                limpar_tela()
                print('Você digitou de forma incoreta, tente novamente: ')


def listar(lista, atributo):
    for index in range(len(lista)):
        print(f'{index+1} > {lista[index][atributo]}')
        

def filtro(lista, dado, tipo):
    encontrados = []
    termo_busca = remover_acentos(dado).lower()
    for item in lista:
        valor_item = remover_acentos(item[tipo]).lower()
        if termo_busca in valor_item:
            encontrados.append(item)
    return encontrados

def remover_acentos(texto):
    texto_limpo = ""
    for letra in texto.lower():
        if letra == 'á' or letra == 'ã' or letra == 'â':
            texto_limpo += 'a'
        elif letra == 'é' or letra == 'ê':
            texto_limpo += 'e'
        elif letra == 'í':
            texto_limpo += 'i'
        elif letra == 'ó' or letra == 'ô' or letra == 'õ':
            texto_limpo += 'o'
        elif letra == 'ú':
            texto_limpo += 'u'
        elif letra == 'ç':
            texto_limpo += 'c'
        else:
            texto_limpo += letra
    return texto_limpo

def filtro_numeral(lista, dado, tipo):
    encontrados = []
    for item in lista:
        if int(item[tipo]) == int(dado):
            encontrados.append(item)
    return encontrados


def tabela(tipo, lista):
    if len(lista) == 0:
        print('Nenhum dado foi encontrado')
    else:
        if tipo == 'selecao':
            console = Console()
            tabela = Table(title="Dados encontrados")
            tabela.add_column("ID", justify="center", style="cyan")
            tabela.add_column("Seleção", justify="center", style="bold")
            tabela.add_column("Grupo", justify="center")
            tabela.add_column("Ranking FIFA", justify="center", style="green")
            tabela.add_column("Títulos", justify="center", style="yellow")
            for s in lista:
                tabela.add_row(str(s["id"]), s["nome"], s["grupo"], str(s["ranking_fifa"]), str(s["titulos"]))
            console.print(tabela)
        elif tipo == 'jogador':
            from selecoes import achar_nome_selecao
            console = Console()
            tabela = Table(title="Dados encontrados")
            tabela.add_column("ID", justify="center", style="cyan")
            tabela.add_column("Jogador", justify="center", style="bold")
            tabela.add_column("Seleção", justify="center")
            tabela.add_column("Posição", justify="center", style="green")
            tabela.add_column("Idade", justify="center", style="bold")
            tabela.add_column("Gols", justify="center", style="yellow")
            for s in lista:
                tabela.add_row(str(s["id"]), s["nome"], achar_nome_selecao(s["selecao_id"]), s["posicao"], str(s["idade"]), str(s["gols"]))
            console.print(tabela)
        elif tipo == 'classificacao':
            console = Console()
            tabela = Table(title="Classificação do grupo",show_lines=True)
            tabela.add_column("ID", justify="center", style="cyan")
            tabela.add_column("Seleção", justify="center", style="bold")
            tabela.add_column("Pontos", justify="center", style="yellow")
            tabela.add_column("Vitórias", justify="center", style="green")
            tabela.add_column("Derrotas", justify="center", style="red")
            tabela.add_column("Empates", justify="center", style="bold")
            tabela.add_column("GP", justify="center", style="green")
            tabela.add_column("GC", justify="center", style="red")
            tabela.add_column("SG", justify="center", style="yellow")
            for s in lista:
                tabela.add_row(str(s["id"]), s["nome"], str(s["pontos"]), str(s["vitorias"]), str(s["derrotas"]), str(s["empates"]), str(s["GP"]), str(s["GC"]), str(s["SG"]))
            console.print(tabela)
            


def checar_se_valido(dado, lista):
    while True:
        escrito = input(dado)
        for item in lista:
            if remover_acentos(item).lower() == remover_acentos(escrito).lower():
                return item
        limpar_tela()
        print('Dado incorreto')
            

def checar_se_valido_v2(dado, lista, atributo):
    while True:
        escrito = input(dado)
        try:
            escrito = int(escrito)
            for item in lista:
                if str(item[atributo]) == str(escrito):
                    return escrito
            else:
                limpar_tela()
                print('Dado incorreto')
        except:
            for item in lista:
                if str(remover_acentos(item[atributo]).lower()) == str(remover_acentos(escrito).lower()):
                    return escrito
            else:
                limpar_tela()
                print('Dado incorreto')