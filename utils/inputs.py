from rich import print

def leia_int(a):
    while True:
        try:
            n = int(input(a))
        except (ValueError,TypeError):
            print('[red]ERRO Digite um número inteiro valido.[/]')
            continue
        else:
            return n


def leia_sn(msg):
    while True:
        resp = input(msg).strip().upper()
        if resp == '':
            print('[red]Você não digitou nada!!![red]')
            continue
        resp = resp[0]
        if resp in ('S','N'):
            return resp
        else:
            print('[red]Opção invalida! Digite S ou N.[/]')

def leia_nome(msg):
    while True:
        resp = input(msg).strip()
        if resp == '':
            print('[red]Nome do produto não pode ser vazio!!![/]')
            continue
        else:
            return resp.capitalize()