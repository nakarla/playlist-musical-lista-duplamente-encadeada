from musica import Musica

class No:    # Nó da lista duplamente encadeada.
    def __init__(self, musica):
        self.musica = musica
        self.anterior = None
        self.proximo = None

class Playlist:      # Lista duplamente encadeada de objetos Musica.
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0
        self.atual = None  # Nó da música tocando agora

    # ---------- AUXILIARES ----------
    def esta_vazia(self):
        return self.inicio is None

    def _obter_no(self, posicao):     # Retorna o nó na posição (0-indexada), ou None se inválida.
        if posicao < 0 or posicao >= self.tamanho:
            return None
        atual = self.inicio
        for _ in range(posicao):
            atual = atual.proximo
        return atual

    def duracao_total(self):        # Soma a duração de todas as músicas e formata como (min):(seg).
        total = 0
        atual = self.inicio
        while atual != None:
            total += atual.musica.duracao
            atual = atual.proximo
        minutos = total // 60
        segundos = total % 60
        if segundos < 10:
            return str(minutos) + ":0" + str(segundos)
        else:
            return str(minutos) + ":" + str(segundos)

    # ---------- ADICIONAR ----------
    def adicionar_inicio(self, musica):
        novo = No(musica)
        if self.esta_vazia():
            self.inicio = self.fim = novo
        else:
            novo.proximo = self.inicio
            self.inicio.anterior = novo
            self.inicio = novo
        self.tamanho += 1
        print(f"✔ '{musica.titulo}' adicionada no início.")

    def adicionar_final(self, musica):
        novo = No(musica)
        if self.esta_vazia():
            self.inicio = self.fim = novo
        else:
            novo.anterior = self.fim
            self.fim.proximo = novo
            self.fim = novo
        self.tamanho += 1
        print(f"✔ '{musica.titulo}' adicionada no final.")

    def adicionar_posicao(self, musica, posicao):
        # Tratamento de casos
        if posicao < 0 or posicao > self.tamanho:
            print(f"✘ Posição inválida. Use entre 0 e {self.tamanho}.")
            return
        if posicao == 0:
            self.adicionar_inicio(musica)
            return
        if posicao == self.tamanho:
            self.adicionar_final(musica)
            return
        # Adicionar em posição 
        novo = No(musica)
        atual = self._obter_no(posicao)
        anterior = atual.anterior

        novo.anterior = anterior
        novo.proximo = atual
        anterior.proximo = novo
        atual.anterior = novo
        self.tamanho += 1
        print(f"✔ '{musica.titulo}' adicionada na posição {posicao}.")

    # ---------- REMOVER ----------
    def remover(self, titulo):
        atual = self.inicio
        while atual != None:
            if atual.musica.titulo.lower() == titulo.lower():
                '''Caso de borda: se o nó removido é o que está tocando,
                   ajusta o ponteiro de reprodução para um vizinho'''
                if atual == self.atual:
                    if atual.proximo != None:
                        self.atual = atual.proximo
                    elif atual.anterior != None:
                        self.atual = atual.anterior
                    else:
                        self.atual = None

                if atual.anterior == None:
                    self.inicio = atual.proximo
                else:
                    atual.anterior.proximo = atual.proximo

                if atual.proximo == None:
                    self.fim = atual.anterior
                else:
                    atual.proximo.anterior = atual.anterior

                self.tamanho -= 1
                print(f"✔ '{atual.musica.titulo}' removida da playlist.")
                return True
            atual = atual.proximo

        print(f"✘ '{titulo}' não encontrada na playlist.")
        return False

    # ---------- BUSCAR ----------
    def buscar(self, titulo):
        atual = self.inicio
        posicao = 0
        while atual != None:
            if atual.musica.titulo.lower() == titulo.lower():
                print(f"✔ Encontrada na posição {posicao}: {atual.musica}")
                return posicao
            atual = atual.proximo
            posicao += 1
        print(f"✘ '{titulo}' não encontrada.")
        return -1

    # ---------- LISTAR ----------
    def listar(self):
        if self.esta_vazia():
            print("🎵 Playlist vazia.")
            return
        print("\n--- PLAYLIST ---")
        atual = self.inicio
        i = 0
        while atual != None:
            print(f"{i}. {atual.musica}")
            atual = atual.proximo
            i += 1
        print(f"Total: {self.tamanho} música(s) | Duração: {self.duracao_total()}\n")

    # ---------- REPRODUÇÃO NAVEGÁVEL ----------
    def _posicao_atual(self):     # Retorna o índice do nó atual na playlist.
        pos = 1
        no = self.inicio
        while no != None:
            if no == self.atual:
                return pos
            no = no.proximo
            pos += 1
        return 0

    def _barra_progresso(self, posicao, total):       # Monta uma barra visual do tipo [■■□□□].
        preenchido = "■" * posicao
        vazio = "□" * (total - posicao)
        return f"[{preenchido}{vazio}]"

    def _mostrar_tocando(self):        # Exibe o painel da música atual com contexto.
        if self.atual == None:
            print("⏹ Nenhuma música em reprodução.")
            return

        pos = self._posicao_atual()
        total = self.tamanho
        barra = self._barra_progresso(pos, total)

        print("\n" + "═" * 50)
        print(f"  ▶ TOCANDO AGORA   {barra}  {pos}/{total}")
        print("═" * 50)
        print(f"  ♪ {self.atual.musica}")
        print("─" * 50)

        if self.atual.anterior !=  None:
            print(f"  ⏮  Anterior : {self.atual.anterior.musica.titulo}")
        else:
            print("  ⏮  Anterior : (início da playlist)")

        if self.atual.proximo != None:
            print(f"  ⏭  Próxima  : {self.atual.proximo.musica.titulo}")
        else:
            print("  ⏭  Próxima  : (fim da playlist)")

        print("═" * 50)

    def iniciar_reproducao(self):
        if self.esta_vazia():
            print("🎵 Playlist vazia. Nada para reproduzir.")
            return False
        self.atual = self.inicio
        return True

    def tocar_atual(self):
        self._mostrar_tocando()

    def proxima(self):    # Tocar próxima música.
        if self.atual == None:
            print("⏹ Nenhuma música em reprodução.")
            return
        if self.atual.proximo == None:
            print("⏹ Fim da playlist. Não há próxima música.")
            return
        self.atual = self.atual.proximo
        self._mostrar_tocando()

    def anterior(self):        # Tocar música anterior.
        if self.atual == None:
            print("⏹ Nenhuma música em reprodução.")
            return
        if self.atual.anterior == None:
            print("⏹ Início da playlist. Não há música anterior.")
            return
        self.atual = self.atual.anterior
        self._mostrar_tocando()

    def reproduzir(self):
        if not self.iniciar_reproducao():     # Se a lista está vazia
            return

        self._mostrar_tocando()

        while True:
            print("\n  [1] ⏭ Próxima   [2] ⏮ Anterior   [3] 🔁 Repetir   [0] ⏹ Sair")
            op = input("  Escolha: ").strip()

            if op == "1":
                self.proxima()
            elif op == "2":
                self.anterior()
            elif op == "3":
                self._mostrar_tocando()
            elif op == "0":
                print("\n⏹ Reprodução encerrada.")
                self.atual = None
                break
            else:
                print("✘ Opção inválida.")