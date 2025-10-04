controle = [1,2,3,4,5,6] #criação de uma lista para controle
positivo = ['sim', 's','ss'] #lista para controle
negativo = ['nao','n','nn','não'] #lista para controle

while True: #inicia um loop infinito (ter cuidado para não ficar um loop infinito mesmo, sempre ter uma rota de escape)
    print('digite 1 caso queira saber os canais de contato disponiveis') #imprime na tela um texto
    print('digite 2 caso queira se cadastrar') #imprime na tela um texto
    print('digite 3 caso queira saber se atente aos requesitos') #imprime na tela um texto
    print('digite 4 caso queira saber se o andameto do seu atendimento') #imprime na tela um texto
    print('digite 5 caso queira agendar seu atendimento')
    print('digite 6 caso queira sair') #imprime na tela um texto

    escolha = int(input('')) #pede para o usuario digitar um numero inteiro

    if (escolha in controle): #verifica se o que o usuario digitou esta dentro da lista
        if(escolha == 1): #verifica se o que usuario digitou é igual a 1
            print('email: sla123@gmail.com')
            print('telefone: 12345-6789')
            print('whatsapp: 11 12345-6789')
        elif(escolha == 2): #verifica se o que usuario digitou é igual a 2
            print('digite 1 caso você não tenha cadastro')
            print('digite 2 caso você queira se cadastra como dentista')
            print('digite 3 caso você queria se cadastrar com voluntario')
            resposta = int(input())
            if (resposta == 1):
                nome = input ('digite seu nome: ') #entrada de dados
                email = input('digite seu email: ') #entrada de dados
                senha = input('digite uma senha forte: ') #entrada de dados
                telefone = int(input('digite seu telefone: ')) #entrada de dados de numeros inteiros
                idade = int(input('digite a sua idade: '))
                while True: #loop
                    print(f'{nome}, está correto?') #pergunta aou usuario se ele digitou o nome certo
                    resposta = input() #pede uma resposta
                    if(resposta in positivo): #vê se a resposta está na lista (positivo)
                        break
                    elif(resposta in negativo): #vê se a resposta está na lista (negativo)
                        print('okk, digite novamente')
                        nome = input ('digite seu nome: ') #pede para o usuario corrigir o nome
                        print(nome)
                while True:
                    print(f'{email}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        email = input ('digite seu email: ')
                        print(email)
                while True:
                    print(f'{telefone}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        telefone = int(input('digite seu telefone: '))
                        print(telefone)
                while True:
                    print(f'{idade}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        idade = int(input('digite seu telefone: '))
                        print(idade)
                print('cadastro finalizado')
            elif(resposta == 2):
                nome = input ('digite seu nome: ') #entrada de dados
                email = input('digite seu email: ') #entrada de dados
                senha = input('digite uma senha forte: ')
                telefone = int(input('digite seu telefone: ')) #entrada de dados de numeros inteiros
                endereço = int(input('digite a seu endereço: '))
                while True: #loop
                    print(f'{nome}, está correto?') #pergunta aou usuario se ele digitou o nome certo
                    resposta = input() #pede uma resposta
                    if(resposta in positivo): #vê se a resposta está na lista (positivo)
                        break
                    elif(resposta in negativo): #vê se a resposta está na lista (negativo)
                        print('okk, digite novamente')
                        nome = input ('digite seu nome: ') #pede para o usuario corrigir o nome
                        print(nome)
                while True:
                    print(f'{email}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        email = input ('digite seu email: ')
                        print(email)
                while True:
                    print(f'{telefone}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        telefone = int(input('digite seu telefone: '))
                        print(telefone)
                while True:
                    print(f'{endereço}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        endereço = int(input('digite seu endereço: '))
                        print(endereço)
                print('cadastro finalizado')
            elif(resposta == 3):
                nome = input ('digite seu nome: ') #entrada de dados
                email = input('digite seu email: ') #entrada de dados
                senha = input('digite uma senha forte: ')
                telefone = int(input('digite seu telefone: ')) #entrada de dados de numeros inteiros
                endereço = int(input('digite a seu endereço: '))
                while True: #loop
                    print(f'{nome}, está correto?') #pergunta aou usuario se ele digitou o nome certo
                    resposta = input() #pede uma resposta
                    if(resposta in positivo): #vê se a resposta está na lista (positivo)
                        break
                    elif(resposta in negativo): #vê se a resposta está na lista (negativo)
                        print('okk, digite novamente')
                        nome = input ('digite seu nome: ') #pede para o usuario corrigir o nome
                        print(nome)
                while True:
                    print(f'{email}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        email = input ('digite seu email: ')
                        print(email)
                while True:
                    print(f'{telefone}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        telefone = int(input('digite seu telefone: '))
                        print(telefone)
                while True:
                    print(f'{endereço}, está correto?')
                    resposta = input()
                    if(resposta in positivo):
                        break
                    elif(resposta in negativo):
                        print('okk, digite novamente')
                        endereço = int(input('digite seu endereço: '))
                        print(endereço)
                print('cadastro finalizado')
        elif (escolha == 3): #verifica se o que usuario digitou é igual a 3
            idade = int(input('digite sua idade: ')) #pergunta para o usuario
            sexo = input('digite seu sexo: ') #pertunta para o usuario
            controleMasc = ['homem','macho','masculino','m','menino'] #cria uma lista para multiplas respostas do usuario
            controleFem = ['mulher','menina','femia','feminino','f'] #cria uma lista para multiplas respostas do usuario
            if (idade <= 17): #verifica se o que usuario digitou é igual ou menor a 17
                 print('você atende aos requerimentos')
            elif (sexo in controleFem): #verifica se o que usuario digitou esta dentro do controleFem
                print('você atende aos requerimentos')
            elif (idade > 17 and sexo in controleFem): #verifica se o que usuario digitou é maior que 17 e se esta dentro do controleFem
                 print('você atende aos requerimentos')
            else:
                print('você não atende aos requerimentos')
        elif(escolha == 4):
            print('você ja possui cadastro?')
            resposta = input()
            if (resposta in positivo):
                    input('digite seu email:')
                    input('digite sua senha:')
                    print('ok, um momento')
            else:
                print('por favor, realize seu cadastro')

        elif(escolha == 5):
            while True:
                print('digite o dia, o mês e a hora que você quer agendar a sua consulata')
                dia = int(input('dia: '))
                mes = int(input('mês: '))
                hora = float(input('hora: '))
                if(0 < dia <= 30 and 0 < mes <= 12 and 7 <= hora <= 19):
                    print('agendado!!')
                    break
                else:
                    print('algo deu errado,tente novamente')
        else:
            break
    else:
        print('perdão poderia repetir?')