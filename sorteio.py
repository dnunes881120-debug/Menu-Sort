import time

nam1 = str(input("DIGITE O PRIMEIRO NOME: "))
nam2 = str(input("DIGITE O SEGUNDO NOME: "))
nam3 = str(input("DIGITE O TERCEIRO NOME: "))

opção = 0
while opção !=5:

    print('''MENU DE SORTEIO
    [ 1 ] PRIMEIRO NOME
    [ 2 ] SEGUNDO NOME
    [ 3 ] TERCEIRO NOME
    [ 4 ] NOVOS NOMES
    [ 5 ] SAIR DO PROGRAMA''')

    opção = int(input("ESCOLHA UMA OPÇÃO: "))

    if opção == 1:
        print(f"VOCÊ ESCOLHEU {nam1}, COMO O PRIMEIRO NOME SORTEADO DA LISTA!!")
    elif opção == 2:
        print(f"VOCÊ ESCOLHEU {nam2}, COMO O SEGUNDO NOME SORTEADO DA LISTA!!")
    elif opção == 3:
        print(f"VOCÊ ESCOLHEU {nam3}, COMO O TERCEIRO NOME SORTEADO DA LISTA!!")
    elif opção == 4:
        print("POR FAVOR, DIGITE NOVAMENTE OS NOMES!!")
        nam1 = str(input("PRIMEIRO NOME: "))
        nam2 = str(input("SEGUNDO NOME: "))
        nam3 = str(input("TERCEIRO NOME: "))
    elif opção == 5:
        print("ENCERRANDO..")
    else:
        print("\033[31mOPÇÃO INVÁLIDA!! TENTE NOVAMENTE!!\033[m")
    print("\033[36m-=-\033[m" * 29)
    time.sleep(2)
print("O SEU PROGRAMA FOI ENCERRADO COM SUCESSO!! VOLTE SEMPRE.. OBRIGADO!!")