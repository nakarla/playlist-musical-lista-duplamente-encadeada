class Musica:     # Representa uma música da playlist.
    def __init__(self, titulo, artista, duracao):
        self.titulo = titulo
        self.artista = artista
        self.duracao = duracao  # Em segundos

    def duracao_formatada(self):      # Converte a duração em segundos para o formato (min):(seg).
        minutos = self.duracao // 60
        segundos = self.duracao % 60
        if segundos < 10:
            return str(minutos) + ":0" + str(segundos)
        else:
            return str(minutos) + ":" + str(segundos)

    def __str__(self):
        return f"{self.titulo} - {self.artista} ({self.duracao_formatada()})"

    def __eq__(self, outro):        # Compara músicas pelo título (case-insensitive).
        if not isinstance(outro, Musica):
            return False
        return self.titulo.lower() == outro.titulo.lower()