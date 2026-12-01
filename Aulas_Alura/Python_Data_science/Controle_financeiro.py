import os
import time
import subprocess

def limpar_terminal():
    if os.name == 'nt':
        subprocess.run('cls', shell=True)
    else:
        subprocess.run(['clear'])

limpar_terminal()
print('---- Bem vindo ao Controle Financeiro! ----\n')
nome = input('Digite o seu nome: ')
while nome.isalpha() == False:
    limpar_terminal()
    print('Seu nome não deve conter números, espaços ou carácteres especiais.\n')
    nome = input('Digite o seu nome: ')
        
saldo = 0
opcao = 0
lista_gastos = []
soma_gastos = 0

def menu():
    print(f'Saldo Atual: R$ {saldo - soma_gastos:.2f}\n')
    print('1 - Adicionar saldo\n2 - Adicionar gastos\n3 - Verificar gastos\n4 - Verificar resumo do mês\n5 - Encerrar programa\n')

def gastos():
    for i, j in enumerate(lista_gastos, start=1):
        for chave, valor in j.items():
            print(f'{i} - {chave}: R$ {valor}')

def verificar_erro():
    limpar_terminal()
    print(f'{'-' * 24}\nDigite uma opcão válida!\n{'-' * 24}')
    time.sleep(1)
    limpar_terminal()
    print('---- Lista de gastos ----\n')
    gastos()

def adicionar_saldo(saldo):
    limpar_terminal()
    print('---- Adicionar saldo ----\n')
    adicionar = input('Digite quanto gostaria de adicionar à conta (0 para retornar): ')
    while type(adicionar) != float or adicionar <= 0:
        try:
            adicionar = float(adicionar)
            if adicionar < 0:
                limpar_terminal()
                print('O valor digitado deve ser positivo, se gostaria de retornar, digite 0.')
                adicionar = input('Digite quanto gostaria de adicionar à conta (0 para retornar): ')
                continue
            if adicionar == 0:
                break
            if adicionar > 10000:
                limpar_terminal()
                print('Só é possível adicionar R$ 10.000 por vez.')
                adicionar = input('Digite quanto gostaria de adicionar à conta (0 para retornar): ')
        except ValueError:
            limpar_terminal()
            print('Digite um valor válido!')
            print(f'{'-' * 24}\n')
            adicionar = input('Digite quanto gostaria de adicionar à conta: ')
    limpar_terminal()
    saldo += adicionar
    if adicionar > 0:
        print(f'\nR$ {adicionar:.2f} Adicionado à conta!')
        time.sleep(1.5)
    return saldo

def adicionar_gastos(soma_gastos, saldo):
    limpar_terminal()
    continuar = 1
    while continuar != 0:
        print('---- Sessão de gastos ----\n')
        gasto = input('Digite o nome do gasto: ')
        while gasto == '':
            limpar_terminal()
            print('O nome do gasto não pode ser vazio!\n')
            gasto = input('Digite o nome do gasto: ')
        
        valor = input('Digite o preço do gasto: ')
        while type(valor) != float:
            try:
                valor = valor.replace(',','.')
                valor = float(valor)
            except ValueError:
                limpar_terminal()
                print('Digite um valor válido!')
                print(f'{'-' * 24}\n')
                valor = input('Digite o preço do gasto: ')
        if valor < 0:
            limpar_terminal()
            print('\nHmm, parece que o valor digitado não se enquadra como gasto.')
            print(f'{'-' * 24}\n')
            print('Caso queira adicionar saldo, digite 2.')
            print('Caso tenha digitado o sinal de menos por acidente, digite 1.')
            print('Caso não tenha sido um acidente, digite 0 para voltar ao menu.\n')
            
            escolha = input('Escolha: ')
            while escolha not in ('1', '0', '2'):
                limpar_terminal()
                print('\nDigite uma opção válida!')
                print(f'{'-' * 24}\n')
                print('Caso queira adicionar saldo, digite 2.')
                print('Caso tenha digitado o sinal de menos por acidente, digite 1.')
                print('Caso não tenha sido um acidente, digite 0 para voltar ao menu.\n')
                escolha = input('Escolha: ')
                
            if escolha == '1':
                limpar_terminal()
                valor = valor * -1
                soma_gastos += valor
                lista_gastos.append({gasto.capitalize(): valor})
                print(f'Gasto {gasto.capitalize()} (R$ {valor:.2f}) adicionado com sucesso!')
            elif escolha == '2':
                limpar_terminal()
                saldo = adicionar_saldo(saldo)
                break
            else:
                limpar_terminal()
                break
        elif valor == 0:
            limpar_terminal()
            print('Se custa 0 reais não é um gasto!')
        else:
            limpar_terminal()
            print(f'Gasto {gasto.capitalize()} (R$ {valor:.2f}) adicionado com sucesso!')
            soma_gastos += valor
            lista_gastos.append({gasto.capitalize(): valor})
        print('\n1 - Adicionar novo valor\n0 - Encerrar')
        escolha = input('\nDigite sua escolha: ')
        limpar_terminal()
        while escolha not in ('1','0'):
            limpar_terminal()
            print('\nDigite uma opção válida!')
            print(f'{'-' * 24}\n')
            print('\n1 - Adicionar novo valor\n0 - Encerrar')
            escolha = input('\nDigite sua escolha: ')
            limpar_terminal()
        if escolha == '0':
            break
    return soma_gastos, saldo

def verificar_gastos(soma_gastos):
    limpar_terminal()
    print('---- Gastos do mês ----\n')
    if lista_gastos == []:
        print('Nenhum gasto foi registrado nesse mês ainda, uhul!')
        input('\nDigite qualquer tecla para retornar: ')
    else:
        gastos()
        print('\nPressione 1 caso queira remover algum gasto\nPressione 0 para retornar')
        opcao = input('\nDigite a sua escolha: ')

        while opcao not in ('1','0'):
            limpar_terminal()
            print(f'{'-' * 24}\nDigite uma opção válida!\n{'-' * 24}')
            time.sleep(1)
            limpar_terminal()
            print('---- Gastos do mês ----\n')
            gastos()
            print('\nPressione 1 caso queira remover algum gasto\nPressione 0 para retornar')
            opcao = input('\nDigite a sua escolha: ')

        if opcao == '1':
            limpar_terminal()
            print('---- Lista de gastos ----\n')
            gastos()
            while True:
                try:
                    remover = input('\nDigite o número correspondente ao gasto que queira remover: ')
                    remover = int(remover)
                    if remover <= 0:
                        raise ValueError
                    remover -= 1
                    for valor in lista_gastos[remover].values():
                        preco = valor
                    break
                except (ValueError, IndexError):
                    verificar_erro()
            soma_gastos -= preco
            lista_gastos.pop(remover)
            limpar_terminal()
            print(f'{'-' * 24}\nGasto removido com sucesso!\n{'-' * 24}')
            time.sleep(1.5)
    return soma_gastos

def resumo_do_mes():
    limpar_terminal()
    print('---- Resumo do mês ----\n')
    print(f'Saldo total: R$ {saldo:.2f}')
    print(f'Gastos totais: R$ {soma_gastos:.2f}')
    if (saldo - soma_gastos) >= 0:
        texto = f'\nSaldo restante: R$ {saldo - soma_gastos:.2f}'
    else:
        texto = f'\nVocê deve R$ {(saldo - soma_gastos) * -1:.2f}'
    print(f'\n{'-' * len(texto)}')
    print(texto)
    opcao = input('\nPressione qualquer tecla para retornar.')

try:
    while opcao != 5:
        limpar_terminal()
        print(f'\nOlá {nome.capitalize()}, o que faremos hoje?\n')
        menu() 
        opcao = input('Digite a opção desejada: ')
        while opcao not in ('1','2','3','4','5'):
            limpar_terminal()
            print(f'{'-' * 24}\nDigite uma opção válida!\n{'-' * 24}')
            time.sleep(1)
            limpar_terminal()
            print(f'\nOlá {nome}, o que faremos hoje?\n')
            menu()
            opcao = input('Digite a opção desejada: ')
        opcao = int(opcao)
        
        if opcao == 1:
            saldo = adicionar_saldo(saldo)
            
        elif opcao == 2:
            soma_gastos, saldo = adicionar_gastos(soma_gastos, saldo)
                    
        elif opcao == 3:
            soma_gastos = verificar_gastos(soma_gastos)
        elif opcao == 4:
            resumo_do_mes()
except Exception as e:
    print(type(e),f'Erro: {e}')
    
finally:
    print('Programa finalizado, até a próxima!')