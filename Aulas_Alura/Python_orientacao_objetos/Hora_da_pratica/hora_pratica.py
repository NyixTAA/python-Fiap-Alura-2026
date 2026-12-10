class Livro:
    def __init__(self, titulo, autor, ano_publicacao):
        self._titulo = titulo
        self._autor = autor
        self._ano_publicacao = ano_publicacao
        self.disponivel = True

    def __str__(self):
        return f'Título do livro: {self._titulo} | Autor: {self._autor} | Ano de publicação: {self._ano_publicacao} | Disponibilidade: {'Disponível' if self.disponivel else 'Indisponível'}'

    def __repr__(self):
        return f"Livro('{self._titulo}', '{self._autor}', {self._ano_publicacao})"

    @property
    def emprestar(self):
        self.disponivel = False

    @staticmethod
    def verificar_disponibilidade(ano):
        livros_disponiveis = [livro for livro in Livro.livros if livro._ano_publicacao == ano and livro.disponivel]
        return livros_disponiveis
    
biografia_davi = Livro('Biografia de Davi','Davi Ramos', 2026)
biografia_davi.emprestar
game_of_thrones = Livro('A song of ice and fire', 'George R. R.',2011)
sim = Livro('Sim','Sim',2011)

Livro.livros = [biografia_davi,game_of_thrones,sim]