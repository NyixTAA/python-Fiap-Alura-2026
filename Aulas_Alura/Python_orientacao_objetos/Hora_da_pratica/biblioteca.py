from Hora_da_pratica.hora_pratica import Livro

ano_especifico = 2011
livros_disponiveis_ano = Livro.verificar_disponibilidade(2011)
print(f'Livros disponíveis em {ano_especifico}: {livros_disponiveis_ano}')