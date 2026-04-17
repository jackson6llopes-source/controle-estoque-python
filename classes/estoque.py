import json
from rich import print
from rich.table import Table
from utils.inputs import leia_int, leia_sn, leia_nome


class EstoqueRepository:

    def salvar(self, estoque):
        with open('estoque.json', 'w', encoding='utf-8') as f:
            json.dump(estoque, f, indent=4, ensure_ascii=False)

    def carregar(self):
        try:
            with open('estoque.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []

class AdicionarEstoque:

    def __init__(self,estoque,salvador):
        self.estoque = estoque
        self.salvador = salvador
    def executar(self):
        cadastro = {}

        while True:
            cadastro.clear()
            cadastro['produto'] = leia_nome('Nome do produto: ')
            cadastro['quantidade'] = leia_int('Quantidade: ')
            confir = leia_sn(
                f'Deseja adicionar o produto {cadastro["produto"]} com a quantidade de {cadastro["quantidade"]} unidades? [S/N] ')

            if confir == 'S':
                for item in self.estoque:
                    if item['produto'] == cadastro['produto']:
                        item['quantidade'] += cadastro['quantidade']
                        break
                else:
                    self.estoque.append(cadastro.copy())

            res1 = leia_sn('Deseja cadastrar mais um produto? [S/N] ')

            if res1 == 'N':
                break
        self.salvador.salvar(self.estoque)

class RemoverProduto:

    def __init__(self,estoque,salvador):
        self.estoque = estoque
        self.salvador = salvador

    def executar(self):
        while True:
            cancelar = leia_nome('Qual o produto você deseja remover do estoque? ')
            resultados = []

            for item in self.estoque:
                if cancelar.lower() in item['produto'].lower():
                    resultados.append(item)

            if not resultados:
                print('Produto não encontrado')
            else:
                for idx, item in enumerate(resultados):
                    print(f'[{idx}] {item["produto"]} - {item["quantidade"]} unidades')

                escolha = leia_int('Escolha o número do produto: ')

                while escolha < 0 or escolha >= len(resultados):
                    print('Opção inválida')
                    escolha = leia_int('Escolha o número do produto: ')


                item_escolhido = resultados[escolha]

                quantidade = leia_int(
                    f'o produto {item_escolhido["produto"]} tem {item_escolhido["quantidade"]} unidades\n'
                    'Quantos você deseja remover? '
                )

                while quantidade > item_escolhido['quantidade'] :
                    print('Você digitou um valor maior do que tem no estoque!')
                    quantidade = leia_int('Digite uma quantidade válida: ')

                while quantidade < 0 :
                    print('Você digitou um valor com o sinal degativo digite apenas o valor que você quer remover!')
                    quantidade = leia_int('Digite uma quantidade válida: ')

                if quantidade == item_escolhido['quantidade']:
                    self.estoque.remove(item_escolhido)
                    print(f'O produto {item_escolhido["produto"]} foi removido')
                else:
                    item_escolhido['quantidade'] -= quantidade
                    print(f'Removido {quantidade} unidades de {item_escolhido["produto"]}')

            cont = leia_sn('Deseja remover mais um produto? [S/N] ')
            if cont == 'N':
                break

        self.salvador.salvar(self.estoque)


class Pesquisar:
    def __init__(self,estoque):
        self.estoque = estoque

    def executar(self):
        resultados = []
        pesq = leia_nome('Digite o nome do produto: ')

        for item in self.estoque:
            if pesq.lower() in item['produto'].lower():
                resultados.append(item)

        if not resultados:
            print('Produto não encontrado')
        else:
            for idx, item in enumerate(resultados):
                print(f'[{idx}] {item["produto"]} - {item["quantidade"]} unidades')

            escolha = leia_int('Escolha o número do produto: ')

            while escolha < 0 or escolha >= len(resultados):
                print('Opção inválida')
                escolha = leia_int('Escolha o número do produto: ')

            pesq = resultados[escolha]

            print(f'Produto {pesq["produto"]} foi encontrado ele contem = {pesq["quantidade"]} unidades')

class Vendas:

    def __init__(self,estoque,salvador):
        self.estoque = estoque
        self.salvador = salvador
        self.vendas = []

    def listavendas(self):
        self.vendas = []

        while True:
            resultados = []

            pesq = leia_nome('Digite o nome do produto: ')

            for produto in self.estoque:
                if pesq.lower() in produto['produto'].lower():
                    resultados.append(produto)

            if not resultados:
                print('Produto não encontrado')
                continue

            for idx, produto in enumerate(resultados):
                print(f'[{idx}] {produto["produto"]}')

            escolha = leia_int('Escolha o número do produto: ')

            while escolha < 0 or escolha >= len(resultados):
                print('Opção inválida')
                escolha = leia_int('Escolha o número do produto: ')

            selecionado = resultados[escolha]

            novo_item = {}
            novo_item['produto'] = selecionado['produto']
            novo_item['quantidade'] = leia_int('Quantidade: ')

            while novo_item['quantidade'] <= 0:
                print('Quantidade inválida!')
                novo_item['quantidade'] = leia_int('Quantidade: ')

            self.vendas.append(novo_item)

            continuar = leia_sn('Adicionar mais produtos? [S/N] ')
            if continuar == 'N':
                break

        return self.vendas



    def executarvendas(self):

        for venda in self.vendas:
            encontrado = False

            for produto in self.estoque:
                if produto['produto'] == venda['produto']:

                    # validação de estoque
                    while venda['quantidade'] > produto['quantidade']:
                        print('Estoque insuficiente!')
                        venda['quantidade'] = leia_int(
                            f'Digite um valor menor que {produto["quantidade"]}: '
                        )

                    produto['quantidade'] -= venda['quantidade']

                    print(f'Venda realizada! Agora restam {produto["quantidade"]} de {produto["produto"]}')

                    encontrado = True
                    break

            if not encontrado:
                print(f'Produto "{venda["produto"]}" não encontrado no estoque!')

        self.salvador.salvar(self.estoque)

class VerEstoque:

    def __init__(self,a):
        self.estoque = a

    def executar(self):
        self.tabela = Table()
        self.tabela.add_column('Codigo', justify='center')
        self.tabela.add_column('Produto', justify='center')
        self.tabela.add_column('Quantidade',justify='center')
        codg = 0
        for indx,item in enumerate(self.estoque):
            codg += 1
            self.tabela.add_row(str(codg), item['produto'], str(item['quantidade']))

        print(self.tabela)

