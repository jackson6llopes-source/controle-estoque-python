from classes.estoque import (
    EstoqueRepository,
    AdicionarEstoque,
    RemoverProduto,
    Pesquisar,
    Vendas,
    VerEstoque
)

from utils.inputs import leia_int, leia_sn, leia_nome

repo = EstoqueRepository()
estoque = repo.carregar()

if not estoque: # Se a lista em persistência JSON estiver vazia ele vai copiar lista estoque
    estoque = [{'produto': 'Livros de romance', 'quantidade': 120},
    {'produto': 'Livros de ficção científica', 'quantidade': 80},
    {'produto': 'Livros de fantasia', 'quantidade': 95},
    {'produto': 'Livros de mistério', 'quantidade': 70},
    {'produto': 'Livros de autoajuda', 'quantidade': 60},
    {'produto': 'Livros didáticos', 'quantidade': 150},
    {'produto': 'Livros infantis', 'quantidade': 110},
    {'produto': 'Livros juvenis', 'quantidade': 85},
    {'produto': 'Dicionários', 'quantidade': 40},
    {'produto': 'Enciclopédias', 'quantidade': 25},
    {'produto': 'Revistas', 'quantidade': 200},
    {'produto': 'Jornais', 'quantidade': 180},
    {'produto': 'Cadernos universitários', 'quantidade': 140},
    {'produto': 'Cadernos brochura', 'quantidade': 160},
    {'produto': 'Agendas', 'quantidade': 75},
    {'produto': 'Blocos de notas', 'quantidade': 130},
    {'produto': 'Canetas esferográficas', 'quantidade': 300},
    {'produto': 'Canetas gel', 'quantidade': 220},
    {'produto': 'Lápis', 'quantidade': 280},
    {'produto': 'Lapiseiras', 'quantidade': 90},
    {'produto': 'Borrachas', 'quantidade': 210},
    {'produto': 'Apontadores', 'quantidade': 170},
    {'produto': 'Marcadores de texto', 'quantidade': 150},
    {'produto': 'Lápis de cor', 'quantidade': 100},
    {'produto': 'Canetinhas', 'quantidade': 95},
    {'produto': 'Tintas guache', 'quantidade': 60},
    {'produto': 'Pincéis', 'quantidade': 55},
    {'produto': 'Réguas', 'quantidade': 120},
    {'produto': 'Esquadros', 'quantidade': 80},
    {'produto': 'Compasso', 'quantidade': 65},
    {'produto': 'Pastas plásticas', 'quantidade': 140},
    {'produto': 'Pastas de arquivo', 'quantidade': 110},
    {'produto': 'Mochilas escolares', 'quantidade': 70},
    {'produto': 'Estojos', 'quantidade': 125},
    {'produto': 'Calculadoras', 'quantidade': 50},
    {'produto': 'Grampeadores', 'quantidade': 45},
    {'produto': 'Grampos', 'quantidade': 200},
    {'produto': 'Tesouras', 'quantidade': 90},
    {'produto': 'Cola branca', 'quantidade': 130},
    {'produto': 'Cola bastão', 'quantidade': 115},
    {'produto': 'Fitas adesivas', 'quantidade': 150},
    {'produto': 'Post-its', 'quantidade': 180},
    {'produto': 'Capas para livros', 'quantidade': 75},
    {'produto': 'Marcadores de página', 'quantidade': 160},
    {'produto': 'Quadros brancos pequenos', 'quantidade': 35},
    {'produto': 'Giz', 'quantidade': 90},
    {'produto': 'Cartolinas', 'quantidade': 220},
    {'produto': 'Papéis sulfite', 'quantidade': 500},
    {'produto': 'Papéis coloridos', 'quantidade': 300},
    {'produto': 'Livros de colorir', 'quantidade': 85}]  # itens e valores criados aleatoriamente só para servir como exemplo de estoque
salvador = EstoqueRepository()

while True: # mantem a lista de menu em loop infinito, até o usuário escolher a opção de saida que nesse caso e o número 6
    print('='*30)
    print('             MENU')
    print('='*30)
    print('Escolha uma opção')
    print('[1] Adicionar produto')
    print('[2] Remover produto do estoque')
    print('[3] Pesquisar produto')
    print('[4] vender produto')
    print('[5] Ver todos produtos do estoque')
    print('[6] Sair')
    print('')
    res = leia_int('Escolha uma opção acima: ')# opção de escolha do menu
    print('')
    if res == 1:# adiciona novo produto ou atualiza quantidade caso já exista no estoque
        adicionar = AdicionarEstoque(estoque,salvador)
        adicionar.executar()

    elif res == 2:# remove produto ou reduz quantidade do estoque com validação de limite
        remover = RemoverProduto(estoque,salvador)
        remover.executar()

    elif res == 3:# Pesquisa em produto mesmo escrevendo parcialmente
        pesquisar = Pesquisar(estoque)
        pesquisar.executar()

    elif res == 4:# realiza venda com validação de estoque
        vendas = Vendas(estoque,salvador)
        vendas.listavendas()
        vendas.executarvendas()


    elif  res == 5:# exibe todos os produtos cadastrados no estoque
        ver = VerEstoque(estoque)
        ver.executar()
    elif res == 6:# Faz a finalização do programa
        break
    else:# opção caso digitem uma valor maior ou menor que um número entre 1 e 6
        print('Digite um número entre 1 e 6: ')

print('*'*30)
print('FIM DO PROGRAMA')

