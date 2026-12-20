from musica import Musica
from playlist import Playlist

menu_principal = '''
===== PLAYLIST =====
1. Reproduzir playlist
2. Buscar música
3. Adicionar música
4. Remover música
5. Listar playlist
0. Sair
'''

menu_adicionar = '''
--- ADICIONAR MÚSICA ---
1. No início
2. No final
3. Em uma posição
0. Voltar
'''

def ler_musica():
    titulo = input("Título: ").strip()
    artista = input("Artista: ").strip()
    while True:
        try:
            duracao = int(input("Duração (em segundos): ").strip())
            if duracao < 0:
                print("✘ Duração não pode ser negativa.")
                continue
            break
        except ValueError:
            print("✘ Digite um número inteiro.")
    return Musica(titulo, artista, duracao)

def main():
    playlist = Playlist()

    while True:
        print(menu_principal)
        op = input("Escolha uma opção: ").strip()

        if op == "1":          # Reproduzir músicas
            playlist.reproduzir()

        elif op == "2":       # Buscar músicas
            titulo = input("Título da música: ").strip()
            playlist.buscar(titulo)

        elif op == "3":        # Adicionar músicas
            while True:
                print(menu_adicionar)
                sub = input("Escolha uma opção: ").strip()

                if sub == "0":
                    break
                elif sub == "1":
                    playlist.adicionar_inicio(ler_musica())
                elif sub == "2":
                    playlist.adicionar_final(ler_musica())
                elif sub == "3":
                    musica = ler_musica()
                    try:
                        pos = int(input("Posição (0-indexada): "))
                        playlist.adicionar_posicao(musica, pos)
                    except ValueError:
                        print("✘ Posição inválida.")
                else:
                    print("✘ Opção inválida.")

        elif op == "4":        # Remover músicas
            titulo = input("Título da música a remover: ").strip()
            playlist.remover(titulo)

        elif op == "5":        # Listar playlists
            playlist.listar()

        elif op == "0":         # Sair
            print("Encerrando...")
            break

        else:
            print("✘ Opção inválida.")

main()