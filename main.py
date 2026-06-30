from utils import *
from partidas import *
from selecoes import *
from jogadores import *
from persistencia import *

def main():
    while True:
        menu = f'''
================== ⚽ COPA MANAGER 2026 — FIFA ⚽ ===================
---------------------------------------------------------------------
Cadastros: {len(selecoes_dados)} seleções | {len(jogadores_dados)} jogadores | {len(partidas_dados)} partidas 
---------------------------------------------------------------------

                    --- SELEÇÕES ---
> 1. Cadastrar seleção  
  2. Listar / ordenar seleções  
  3. Buscar seleção por nome  
  4. Filtrar por grupo ou confederação  

                    --- JOGADORES ---
> 5. Cadastrar jogador  
  6. Listar / ordenar jogadores  
  7. Filtrar jogadores    

                    --- PARTIDAS ---
> 8. Cadastrar partida 
  9. Listar partidas  
  10. Tabela de classificação por grupo  
  
                    --- ESTATÍSTICAS ---
> 11. Estatísticas (Seleções)
  12. Estatísticas (Jogadores)

                    --- SISTEMA ---
> 13. Salvar dados 
  14. Remover dados
  0. Sair (salva automaticamente)  

=====================================================================
Escolha uma opção: '''
        comando = faixa(menu, 0, 14)
        if comando == 1:
            limpar_tela()
            print('Você deseja mesmo cadastrar uma seleção? 0 - não, 1 - sim ')
            decisao = faixa('> ', 0, 1)
            if decisao == 0:
                input('Pressione Enter para retornar ao Menu.')
                limpar_tela()
            else:
                print('Cadastre uma seleção no formato padrão')
                cadastrar_selecao(selecoes_dados)
                
        elif comando == 2:
            limpar_tela()
            atributos = checar_se_atributos_validos('seleção', 'Ordenar por qual atributo? (nome / ranking_fifa / titulos): ')
            ordem = faixa('Ordem? (0 - Crescente / 1 - Decrescente): ', 0, 1)
            if ordem == 0:
                ordem = False
            else:
                ordem = True
            selecoes_ordenadas = ordenar_por_atributo(selecoes_dados, atributos, ordem)             
            tabela_selecoes(selecoes_ordenadas)
            print(f"Listagem feita por '{atributos}' em ordem '{'crescente' if ordem == False else 'decrescente'}'.")
            input('Pressione Enter para retornar ao menu')
            limpar_tela()
            
        elif comando == 3:
            limpar_tela()
            nome = input('Insira o nome da seleção: ')
            print('')
            encontrados = filtro(selecoes_dados, nome, 'nome')
            tabela('selecao', encontrados)
            input('Pressione Enter para retornar ao menu')
            limpar_tela()
        
        elif comando == 4:
            limpar_tela()
            print('Você deseja filtrar por grupos ou por confederações? 0 - grupos, 1 - confederações')
            tipo = faixa('> ', 0, 1)
            if tipo == 0:
                tipo = 'grupo'
                print('Selecione o grupo: (Digite a letra)')
                for gp in grupos:
                    print(f' - {gp}', end= ' - ')
                print('')
                grupo = checar_se_valido('> ', grupos)
                print('')
                encontrados = filtro(selecoes_dados, grupo, tipo)
                tabela('selecao', encontrados)
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
                
            else:
                tipo = 'confederacao'
                print('Selecione a Confederação: (Digite a Sigla)')
                for conf in confederacoes:
                    print(f'> {conf}')
                confederacao = checar_se_valido('-- ', confederacoes)
                print('')
                encontrados = filtro(selecoes_dados, confederacao, tipo)
                tabela('selecao', encontrados)
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
        
        elif comando == 5:
            if len(selecoes_dados) == 0:
                print('Por favor, cadastre uma seleção antes de cadastrar um jogador.')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
            else:
                limpar_tela()
                print('Você deseja mesmo cadastrar uma jogador? 0 - não, 1 - sim ')
                decisao = faixa('> ', 0, 1)
                if decisao == 0:
                    input('Pressione Enter para retornar ao Menu.')
                    limpar_tela()
                else:
                    print('Cadastre uma jogador no formato padrão')
                    cadastrar_jogadores(jogadores_dados)
                
        elif comando == 6:
            limpar_tela()
            atributos = checar_se_atributos_validos('jogador', 'Ordenar por qual atributo? (nome / gols / idade): ')
            ordem = faixa('Ordem? (0 - Crescente / 1 - Decrescente): ', 0, 1)
            if ordem == 0:
                ordem = False
            else:
                ordem = True
            jogadores_ordenados = ordenar_por_atributo(jogadores_dados, atributos, ordem)             
            tabela_jogadores(jogadores_ordenados)
            print(f"Listagem feita por '{atributos}' em ordem '{'crescente' if ordem == False else 'decrescente'}'.")
            input('Pressione Enter para retornar ao menu')
            limpar_tela()
            
        elif comando == 7:
            limpar_tela()
            print('Você deseja filtrar por seleções ou por posições? 0 - seleções, 1 - posições')
            tipo = faixa('> ', 0, 1)
            if tipo == 0:
                tipo = 'selecao_id'
                print('Selecione a seleção: (Digite o ID)')
                listar(selecoes_dados, 'nome')
                selecao_id = checar_se_valido_v2('-- ', selecoes_dados,'id')
                print('')
                encontrados = filtro_numeral(jogadores_dados, selecao_id, tipo)
                tabela('jogador', encontrados)
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
            
            elif tipo == 1:
                tipo = 'posicao'
                posicao = checar_se_valido('Qual posição?(Goleiro/Zagueiro/Meio/Atacante): ', posicoes)
                print('')
                encontrados = filtro(jogadores_dados, posicao, tipo)
                tabela('jogador', encontrados)
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
                
        elif comando == 8:
            if len(selecoes_dados) == 0:
                print('Por favor, cadastre uma seleção antes de cadastrar uma partida.')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
            else:
                limpar_tela()
                print('Você deseja mesmo cadastrar uma partida? 0 - não, 1 - sim ')
                decisao = faixa('> ', 0, 1)
                if decisao == 0:
                    input('Pressione Enter para retornar ao Menu.')
                    limpar_tela()
                else:
                    print('Cadastre uma partida no formato padrão')
                    cadastrar_partida(partidas_dados)
            
        elif comando == 9:
            tabela_partidas(partidas_dados)
            input('Pressione Enter para retornar ao menu')
            limpar_tela()
            
        elif comando == 10:
            for gp in grupos:
                print(f' - {gp}', end=' - ')
            print('')
            print('Selecione o grupo para ver a classificação: (Digite a letra)')
            grupo = checar_se_valido('> ', grupos)
            tabela_classificacao(grupo)
            input('Pressione Enter para retornar ao menu')
            limpar_tela()
            
        elif comando == 11:
            if len(selecoes_dados) > 0:
                listar(selecoes_dados, 'nome')
                print('Selecione a Seleção que você deseja checar (Escreva o ID)')
                selecao = checar_se_valido_v2('> ', selecoes_dados, 'id')
                checar_estatisticas_selecao(selecao)
                print('')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
            else:
                print('Nenhuma seleção encontrada.')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
                
        elif comando == 12:
            if len(jogadores_dados) > 0:
                checar_estatisticas_jogadores(jogadores_dados)
                print('')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
            else:
                print('Nenhum jogador encontrado.')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
            
        elif comando == 13:
            if len(selecoes_dados) > 0:
                salvar_dados('selecoes.txt', selecoes_dados, 'seleção')
                print(f'- selecoes.txt ({len(selecoes_dados)} registros) [OK]')
                if len(jogadores_dados) > 0:
                    salvar_dados('jogadores.txt', jogadores_dados, 'jogador')
                    print(f'- jogadores.txt ({len(jogadores_dados)} registros) [OK]')
                if len(partidas_dados) > 0:
                    salvar_dados('partidas.txt', partidas_dados, 'partida')
                    print(f'- partidas.txt ({len(partidas_dados)} registros) [OK]')
                print('Salvando dados...')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
            else:
                print('Nenhum dado encontrado')
                input('Pressione Enter para retornar ao menu')
                limpar_tela()

        elif comando == 14:
            print('Você deseja mesmo remover um dado? 0 - não, 1 - sim ')
            decisao = faixa('> ', 0, 1)
            if decisao == 0:
                input('Pressione Enter para retornar ao Menu.')
                limpar_tela()
            else:
                limpar_tela()
                print('Qual tipo de dado você quer remover?(Seleção/Jogador/Partida)')
                escolha = checar_se_valido('> ', dados)
                remover_dado(escolha)
                input('Pressione Enter para retornar ao menu')
                limpar_tela()
                
        elif comando == 0:
            print('Você deseja mesmo sair? 0 - não, 1 - sim ')
            decisao = faixa('> ', 0, 1)
            if decisao == 0:
                input('Pressione Enter para retornar ao Menu.')
                limpar_tela()
            else:
                salvar_dados('selecoes.txt', selecoes_dados, 'seleção')
                salvar_dados('jogadores.txt', jogadores_dados, 'jogador')
                salvar_dados('partidas.txt', partidas_dados, 'partida')
                input('Até mais!')
                limpar_tela()
                break
               
main()
