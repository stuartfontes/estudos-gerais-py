# #                        CONSIDERAÇÕES PARA QUEM FOR UTILIZAR ESSE ARQUiVO PARA ESTUDO, SEMPRE QUE FOR RODAR O CÓD. É NECESSÁRIO TRANSFORMAR O RESTANTE EM COMENTÁRIO, DEIXO SEM PARA VISUALIZAÇÃO MAIS SIMPLES DO QUE HÁ ESCRITO

# #                                                                     BÁSICO PARA SE ENTENDER
# # O que é uma váriavel - váriavel é um local reservado na memória ram do computador que é usada para armazenar de forma temporária os arquivos que um programa utiliza, no caso do python é utilizado o sinal "="
# # quando adicionar um valor a uma variável (=) utilizar também ('), pois o valor é uma string de dados que está relacionado a textos, sempre terão um nome (que é sua identificação), o tipo de dado especificado (que não é necessário especificar)
# # um tamanho (que é o quanto ela ocupa na memória)

# # print - é um comando de saída de dados e precisa utilizar (), assim como em toda função

media = 0
n1 = n2 = n3 = n4 = 0.0
nome, idade = 'Stuart', 24
estado = True

# # Função type() para verificar os tipos de funções

# # Atalho para utilizar toda uma parte selecionada como comentário 'CTRL + K + C', para descomentar 'CTRL + K + U'

print(type(media))
print(type(n2))
print(type(nome))
print(type(estado))
print(type(1+2j))

# # esse código acima é uma explicação dos tipos de variáveis, no VSCODE há uma função pressionando 'ALT + SHIFT + baixo' para copiar a ultima linha digitada
# # a primeira variável é do tipo 'int' que são números inteiros,
# # a segunda é do tipo 'float', que são números de ponto flutuante, que significa fracionários
# # a terceira variável é do tipo 'str', que são variáveis do tipo String, que são linhas/nomes
# # a quarta variável é do tipo 'bool', que é um estado lógico que foi atribuido, vem do tipo lógico/booleano
# # a quinta variável é do tipo 'compelex' que vem do número complexo, utilizado em cálculos de circuitos elétricos

# # Função isinstance(),
# # o que faz? ela retorna um valor verdadeiro se a variável/dado for de um determinado tipo que você vai especificar e retorna falso se não for

a = 10
b = 'Sol'
print(isinstance(a, (int, float)))

a = 40
c = 3
r = a * c
print(r)

#                                                               OPERADORES ARITMÉTICOS 
# # Os operadores aritméticos são:
# #  '+' para soma; '-' para subtração; '*' para multiplicação; '/' para divisão real; '//' para divisão inteira; '%' para módulo (MOD); '**' para potenciação
# # Função 'input' - é utilizada quando quero que o usuário que estiver rodando o programa utilize de suas informações e insira dados no programa

x=input('digite a quantidade de parcerlas:')
y=input('digite o valor das parcelas:')

z=x*y

print('A quantidade a ser paga é:', z)

# # Dessa forma acima, o código daria erro na syntax, e para sanar esse erro utilizamos a variável de tipo 'casting', no caso 'int', que nada mais é que permitir que seja digitado algo pelo usuário

# #                                                             CODE na forma correta

x=int(input('digite a quantidade de parcerlas:'))
y=float(input('digite o valor das parcelas:'))

z=x*y


print('A quantidade a ser paga é:', z)

# # Utilizei o float acima pois no meu teste quis rodar um programa que calcula o valor de uma dívida via sistema, ex: bancos, lojas e afins 
# #um código mais a fundo seria:

def mensagem_de_inicio():
    print('Olá, seja bem vindo a Zézinho cartões, siga as instruções para que seja calculado seus juros;')
mensagem_de_inicio()

x=int(input("Insira a quantidade de parcelas restantes: "))
y=float(input("Insira o valor das parcelas a serem pagas, siga conforme os exemplos utilizáveis '1234.5' '12345': "))
z=y*x

print("O valor restante da dívida é: ",z)
print("Agradecemos o contato, tenha uma boa tarde e uma excelente semana, nosso horário de funcionamento é segunda a sexta das 08:00 às 18:00")

# # #                                        Um código bem estruturado utilizando de diversas funções seria:
#                                                               MULTIPLICADOR DE DÍVIDAS 
def mensagem_de_inicio():
    print('Olá, seja bem-vindo à Zézinho cartões')
    print('Siga as instruções para que seus juros sejam calculados de forma adequada e correta')
    print('Primeira instrução: Nosso programa roda números inteiros e fracionados, para utilizar números fracionados basta utilizar um ponto')
    print('Nosso código não utiliza vírgulas')
    print('Segunda instrução: Não xingue nosso programador, ele está aprendendo e por isso merece respeito, o programador agradece :) \n')


# Acima utilizei o def, que é utilizado para separar o cód. em blocos, o \n é utilizado para quebrar linha, após o \n o restante pula uma linha, além disso nada de mais

def obter_dados():
    while True:
        try:
            quantidade_parcelas = int(input('Insira a quantidade de parcelas restantes da sua dívida: '))
            break
        except ValueError:
            print('Insira um número de parcelas válidos, não são aceitos números fracionados')
            
    while True:
        try:
            valor_parcela = float(input('Insira o valor das parcelas: '))
            break
        except ValueError:
            print('Insira um valor válido, utilize ponto para números fracionados') 
                    
    return quantidade_parcelas,valor_parcela 
    # Função para obter os dados do usuário
    

# Aqui utilizei o return que serve para encerrar uma função e devolver o valor onde ela foi chamada

def calcular_valor_restante(quantidade_parcelas, valor_parcela):
    # Calcula o valor total restante da dívida
    return quantidade_parcelas * valor_parcela

def exibir_resultado(valor_restante):
    # Exibe o resultado do cálculo
    print(f"\nO valor restante da dívida é: R$ {valor_restante:.2f}")
   
    

# Aqui foi utilizado o f-string, que é basicamente uma função para permitir variáveis e expressões dentro de uma string, é utilizado juntamente à `{}`
# Também é utilizado a função {valor_restante:.2f} que é uma operação para me entregar apenas duas casas decimais do resultado que eu pedi, utilizei pois se trata de dinheiro


def main():
    mensagem_de_inicio()
    
    while True:
        quantidade_parcelas, valor_parcela = obter_dados()
        valor_restante = calcular_valor_restante(quantidade_parcelas, valor_parcela)
        exibir_resultado(valor_restante)

        repetir = input('Deseja calcular novamente outra dívida? (s/n): ').lower()
        if repetir != 's':
            print ('Agradecemos o contato, tenha uma excelente semana')
            print ('Nosso horário comercial de funcionamento é: Seg. à Sex. 00:30 às 18:30')
            break
    
# Aqui basicamente é direcionando a def main para rodar por etapas todos os módulos que eu criei 

if __name__ == "__main__":
    main()

#                                                                       OPERADORES LÓGICOS 
# # # Utilizei if __name__ == "__main__": para controlar a execução do código, permite que o aplicativo rode apenas quando executado diretamente, e não quando for importado de outro módulo, basicamente preciso rodar por aqui 

# # Os sinais dos comparadores são: 
# # == - Igual a, é uma operação para comparar dois valores e ver se são iguais entre si, se forem iguais ele retorna um valor 'True', se não forem, retorna 'False'
# # =! - Diferente de, é o inverso do igual, verifica se são diferentes, se for diferente retorna 'True', se não forem, retorna 'False'
# # > - Maior que, verifica se x número é maior que y número
# # < - Menor que, verifica se x número é menor que y número
# # >= Maior ou igual a, verifica se x número é maior ou igual a y número
# # <= Menor ou igual a, verifica se x número é menor ou igual a y número

x = y = z = False
n1 = n2 = 0
n1 = int(input("Digite um número: "))
n2 = int(input("Digite um segundo número: "))

x = n1 == n2
print("São iguais?", x, '\n')

y = n1 != n2 
print('São diferentes?' + str(y))
# O operador de concaquenação '+' é uma alternativa para ',' porém só pode ser utilizado com operadores do mesmo tipo --no caso string-- por isso é necessário a formatação da variável Y (através do str)

z = n1 > n2 
print(n1, ' É maior que ', n2, '?', z, '\n')
#                                                                     COMPARADOR DE NÚMEROS 
def mensagem_de_inicio():
    print("Olá, seja bem-vindo ao programa de Comparação Numérica para crianças em fase de aprendizam de matemática básica!")
    print("\nEste programa foi feito especialmente para desenvolvimento de crianças em matemática/informática básica.")
    print("Vamos comparar três números e descobrir quem é o maior, o menor e colocar tudo em ordem.")
    print("Dica: escolha seus números com sabedoria...\n")

def obter_dado(qual):
    while True:
        try:
            return float(input(f"Digite o {qual} número: "))
        except ValueError:
            print("Por favor, digite um número inteiro ou fracionado válido! Dica: utilize ponto caso seja um número fracionado.")

# Aqui foi utilizado o 'while True' para loopar até que seja digitado um número válido, o try vem para testar operações que podem dar erro (muito utilizados para rodar conversoes do tipo int e float, acesso a recursos externos como internet e api's, divisões e afins)
# O 'except ValueError' vem juntamente ao try para evitar quebra no código e protegendo a aplicação, caso dê erro ele retorna a mensagem 

def comparar_numeros(a, b, c):
    print(f"\nNúmeros recebidos: {a}, {b}, {c}")

    # Verifica o maior
    if a >= b and a >= c:
        maior = a
    elif b >= a and b >= c:
        maior = b
    else:
        maior = c

    # Verifica o menor
    if a <= b and a <= c:
        menor = a
    elif b <= a and b <= c:
        menor = b
    else:
        menor = c

    print(f"Maior número: {maior}")
    print(f"Menor número: {menor}")

    # Ordenação simples sem usar sorted()
    if a <= b <= c:
        ordem = [a, b, c]
    elif a <= c <= b:
        ordem = [a, c, b]
    elif b <= a <= c:
        ordem = [b, a, c]
    elif b <= c <= a:
        ordem = [b, c, a]
    elif c <= a <= b:
        ordem = [c, a, b]
    else:
        ordem = [c, b, a]

    print(f"Ordem crescente: {ordem}")
    print(f"Ordem decrescente: {ordem[::-1]}\n")
    # [::-1] foi utilizado para inverter a ordem para decrescente 


def main():
    mensagem_de_inicio()

    while True:
        n1 = obter_dado("primeiro")
        n2 = obter_dado("segundo")
        n3 = obter_dado("terceiro")

        comparar_numeros(n1, n2, n3)

        repetir = input("Deseja comparar outros três números? (s/n): ").lower()
        if repetir != 's':
            print("Obrigado por usar o comparador! Até a próxima!")
            break

if __name__ == "__main__":
    main()


                                        #  TESTES PARA O FIM DE SEMANA, CALCULAR O VALOR DE CINCO DÍVIDAS (SEJAM PARCELADAS OU NÃO), ORDENA-LAS POR ORDEM CRESCENTE E DECRESCENTE E DESTACAR AS DÍVIDAS ACIMA DE 10K

def mensagem_principal():
    print("Seja bem vindo ao somador de dívidas"'\n')
    print("Este programa foi desenvolvido para somar o valor de até cinco dívidas (mesmo que sejam através de dívidas de cartão de crédito), e ordena-las entre as maiores, priorizando as que estão acima de 10 mil")
    print("Nosso programa roda com números inteiros e fracionados, para somar fracionados basta utilizar um ponto para separação das casas decimais"'\n')

def divida1(): 
    while True:
        try:
            parcela = input("Sua dívida é parcelada? (s/n): ").lower().strip()

            if parcela in ['s','sim','sin']:
                quantidade1_divida1 = int(input("Digite a quantidade de parcelas restantes: "))
                valor1_divida1 = float(input("Digite o valor das parcelas: R$ "))
                valor2_divida1 = None
                return quantidade1_divida1, valor1_divida1, valor2_divida1
            
            elif parcela in ['n','nao','não']:
                quantidade1_divida1 = None
                valor1_divida1 = None 
                valor2_divida1 = float(input("Digite o valor total da sua dívida: R$ ")) 
                return quantidade1_divida1, valor1_divida1, valor2_divida1 
            raise ValueError("Digite caracteres válidos; \n")
    
        except ValueError as y:
            print(f"Erro: {y}. Digite apenas caracteres de acordo com as instruções ")
 
        

def soma_divida1():
     quantidade1_divida1, valor1_divida1, valor2_divida1 = divida1()

     if quantidade1_divida1 is not None and valor1_divida1 is not None:
        n1 = valor1_divida1 * quantidade1_divida1
        print(f"A soma total da sua dívida é de: R$ {n1:.2f}")
        return n1 

     else:
        n1 = valor2_divida1
        print(f"A soma total da sua dívida é de: R$ {n1:.2f}")
        return n1
     
def divida2():
    while True:
        try:
            parcela2 = input("Sua segunda dívida é parcelada?: (s/n): ").lower().strip()
            if parcela2 in ['s','sim','sin']:
                quantidade1_divida2 = int(input("Digite a quantidade de parcelas restantes da sua segunda dívida: "))
                valor1_divida2 = float(input("Digite o valor das parcelas da sua segunda dívida: R$ "))
                valor2_divida2 = None
                return quantidade1_divida2, valor1_divida2, valor2_divida2
        
            elif parcela2 in ['n','não','nao']:
                quantidade1_divida2 = None
                valor1_divida2 = None
                valor2_divida2 = float(input("Digite o valor total da sua segunda dívida: R$ "))
                return quantidade1_divida2, valor1_divida2, valor2_divida2
            raise ValueError("Digite caracteres válidos; \n")
        
        except ValueError as y:
            print(f"Erro: {y}. Digite apenas caracteres de acordo com as instruções ")

def soma_divida2():
    quantidade1_divida2, valor1_divida2, valor2_divida2 = divida2()

    if quantidade1_divida2 is not None and valor1_divida2 is not None:
        n2 = valor1_divida2 * quantidade1_divida2
        print(f"A soma total da sua segunda dívida é de: R$ {n2:.2f}")
        return n2
    
    else:
        n2 = valor2_divida2
        print(f"A soma total da sua segunda dívida é de: R$ {n2:.2f}")
        return n2 

def divida3():
    while True:
        try:
            parcela3 = input("Sua terceira dívida é parcelada?: (s/n): ").lower().strip()
            if parcela3 in ['s','sim','sin']:
                quantidade1_divida3 = int(input("Digite a quantidade de parcelas restantes da sua terceira dívida: "))
                valor1_divida3 = float(input("Digite o valor das parcelas da sua terceira dívida: R$ "))
                valor2_divida3 = None
                return quantidade1_divida3, valor1_divida3, valor2_divida3
        
            elif parcela3 in ['n','não','nao']:
                quantidade1_divida3 = None
                valor1_divida3 = None
                valor2_divida3 = float(input("Digite o valor total da sua terceira dívida: R$ "))
                return quantidade1_divida3, valor1_divida3, valor2_divida3
            raise ValueError("Digite caracteres válidos; \n")
            
        except ValueError as y:
            print(f"Erro: {y}. Digite apenas caracteres de acordo com as instruções ")
            
        
def soma_divida3():
    quantidade1_divida3, valor1_divida3, valor2_divida3 = divida3()

    if quantidade1_divida3 is not None and valor1_divida3 is not None:
        n3 = valor1_divida3 * quantidade1_divida3 
        print(f"A soma total da sua terceira dívida é de: R$ {n3:.2f}")
        return n3
    
    else:
        n3 = valor2_divida3 
        print(f"A soma total da sua terceira dívida é de: R$ {n3:.2f}")
        return n3
    
def divida4():
    while True:
        try:
            parcela4 = input("Sua quarta dívida é parcelada?: (s/n): ").lower().strip()
            if parcela4 in ['s','sim','sin']:
                quantidade1_divida4 = int(input("Digite a quantidade de parcelas restantes da sua quarta dívida: "))
                valor1_divida4 = float(input("Digite o valor das parcelas da sua quarta dívida: R$ "))
                valor2_divida4 = None
                return quantidade1_divida4, valor1_divida4, valor2_divida4
        
            elif parcela4 in ['n','não','nao']:
                quantidade1_divida4 = None
                valor1_divida4 = None
                valor2_divida4 = float(input("Digite o valor total da sua quarta dívida: R$ "))
                return quantidade1_divida4, valor1_divida4, valor2_divida4 
            raise ValueError("Digite caracteres válidos; \n")
            
        except ValueError as y:
            print(f"Erro: {y}. Digite apenas caracteres de acordo com as instruções ")
            

def soma_divida4():
    quantidade1_divida4, valor1_divida4, valor2_divida4 = divida4()
    if quantidade1_divida4 is not None and valor1_divida4 is not None:
        n4 = valor1_divida4 * quantidade1_divida4 
        print(f"A soma total da sua quarta dívida é de: R$ {n4:.2f}")
        return n4
    else:
        n4 = valor2_divida4 
        print(f"A soma total da sua quarta dívida é de: R$ {n4:.2f}")
        return n4

def divida5():
    while True:
        try:
            parcela5 = input("Sua quinta dívida é parcelada?: (s/n): ").lower().strip()
            if parcela5 in ['s','sim','sin']:
                quantidade1_divida5 = int(input("Digite a quantidade de parcelas restantes da sua quinta dívida: "))
                valor1_divida5 = float(input("Digite o valor das parcelas da sua quinta dívida: R$ "))
                valor2_divida5 = None
                return quantidade1_divida5, valor1_divida5, valor2_divida5 
    
            elif parcela5 in ['n','não','nao']:
                quantidade1_divida5 = None
                valor1_divida5 = None
                valor2_divida5 = float(input("Digite o valor total da sua quinta dívida: R$ "))
                return quantidade1_divida5, valor1_divida5, valor2_divida5
            raise ValueError("Digite caracteres válidos; \n")
            
        except ValueError as y:
            print(f"Erro: {y}. Digite apenas caracteres de acordo com as instruções ")
            
    
def soma_divida5():
    quantidade1_divida5, valor1_divida5, valor2_divida5 = divida5()
    if quantidade1_divida5 is not None and valor1_divida5 is not None:
        n5 = valor1_divida5 * quantidade1_divida5
        print(f"A soma total da sua quinta dívida é de: R$ {n5:.2f}\n")
        return n5
    
    else:
        n5 = valor2_divida5 
        print(f"A soma total da sua quinta dívida é de: R$ {n5:.2f}\n")
        return n5 
    
def soma_total():
    n1 = soma_divida1()
    n2 = soma_divida2()
    n3 = soma_divida3()
    n4 = soma_divida4()
    n5 = soma_divida5()
    total = n1 + n2 + n3 + n4 + n5
    print(f"A soma total das suas dívidas é de: R$ {total:.2f}\n")
    return total, n1,n2,n3,n4,n5 

def ordenacao_f1():
     while True:
        ordenacao1_f1 = bool(input("Pressione ENTER caso deseje ordenar suas dívidas:  "))
        if ordenacao1_f1 == False:
            print("Gerando a ordenação de suas dívidas, priorizando todas acima de 10K; Aguarde.\n")
            return ordenacao1_f1 
        elif ordenacao1_f1 == True:
            print("Encerrando o programa, agradecemos a utilização, para dúvidas: reddit - u/MStuartGOD / linkedin - linkedin.com/in/mauricio-stuart-fontes-83b45318a\n")
            break

def ordenacao_f2(n1,n2,n3,n4,n5):
    ordenacao1_f2 = ordenacao_f1()
    ordenacao2_f2 = sorted([n1,n2,n3,n4,n5])
    ordenacao3_f2 = sorted([n1,n2,n3,n4,n5], reverse = True)
    formatado1 = ", ".join([f"R${valor:.2f}"for valor in ordenacao2_f2])
    formatado2 = ", ".join([f"R${valor:.2f}"for valor in ordenacao3_f2])

    if ordenacao1_f2 is False:
        print(f"A ordem crescente das dívidas é: R${formatado1}")
        print(f"A ordem decrescente das dívidas é: R${formatado2}\n")

def priorizacao_f1():
    while True:
        try:
            priorizacao1_f1 = bool(input("Pressione ENTER para separar todas suas dívidas acima de 10K: "))
            if priorizacao1_f1 == False:
                print("Gerando a priorização das suas dívidas em valores acima de 10K; Aguarde.")
                return priorizacao1_f1
            elif priorizacao1_f1 == True:
                print("Encerrando o programa, agradecemos a utilização, para dúvidas: reddit - u/MStuartGOD / linkedin - linkedin.com/in/mauricio-stuart-fontes-83b45318a\n") 
                break 
        except ValueError:
            print("Digite caracteres válidos;")

def priorizacao_f2(n1,n2,n3,n4,n5):
    priorizacao1_f1 = priorizacao_f1()
    if priorizacao1_f1 is False:
        priorizacao2_f2 = [x for x in [n1,n2,n3,n4,n5]if x >= 10000]
    if priorizacao2_f2:
        print("Suas dívidas acima de 10K são: \n")
        for priorizacao3_f2 in priorizacao2_f2:
            print(f"R$ {priorizacao3_f2:.2f}")
        return priorizacao3_f2
    else:
        print("Não há dívidas acima de 10K;")     
        return []
        
def new_test():
    while True:
        new_test = bool(input("Para calcular novamente as dívidas, pressione ENTER "))
        if new_test == False:
            print("Gerando novas dívidas, aguarde\n")
            divida1()
            divida2()
            divida3()
            divida4()
            divida5()

        elif new_test == True:
            print("Encerrando o programa, agradecemos a utilização, para dúvidas: reddit - u/MStuartGOD / linkedin - linkedin.com/in/mauricio-stuart-fontes-83b45318a ")
            break

def main():

    mensagem_principal()
    total,n1,n2,n3,n4,n5 = soma_total()
    ordenacao_f2(n1,n2,n3,n4,n5)
    priorizacao_f2(n1,n2,n3,n4,n5)
    new_test()


if __name__ == "__main__":
    main()