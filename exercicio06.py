# Crie um programa que mostre na tela 5 repetições usando duas formas
# diferentes:
# (1) um laço for, que percorre um número fixo de vezes,
# e (2) um laço while, que repete até que uma condição deixe de ser
# verdadeira

for num in range (1,6):
    print(f"{num}º Aluno (for)")

contador = 1
while  True:
    print(f"{contador}ºAluno (While)")
    contador+= 1 
    if contador % 5 == 0:
        n1= input("Você quer continuar a contar?")
        if n1.lower()=="não":
            print("Ok,parando o laço...")
            break 
        else: 

            pass
contador+= 1 