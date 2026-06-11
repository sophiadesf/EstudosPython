'''Exercício 1'''

# Crie um dicionário que represente um produto de uma loja. 
# Ele deve conter as chaves: nome, preco e quantidade_estoque. 
# Escreva um código que calcule e exiba o valor total do estoque 

# produto = {
#     "nome": "Celular",
#     "preco": 2000.00,
#     "qntd_estoque": 600
#            }
# print(produto)
# total = produto["preco"]* produto["qntd_estoque"]
# print(f"O valor total desse produto, contando todos do estoque é: {total}")

'''Exercício 2'''

# Crie um dicionário chamado cardapio 
# onde as chaves são os nomes de 3 pratos/bebidas 
# e os valores são os preços (ex: "Hambúrguer": 25.00).

# Utilizando o método .keys(), faça um laço for 
# para imprimir apenas o nome de todos os pratos disponíveis
# Utilizando o método .values(), faça outro laço for 
# para imprimir apenas os preços do cardápio.

# cardapio = {
#     "Lanche1": "Hamburguer", "preco": 20.00,
#     "Lanche2": "Sanduiche", "preco": 13.00,
#     "Lanche3": "X Salada", "preco": 22.00
#             }

#usando o keys() aparece os nomes (ex lanche1)
#for lanches in cardapio.keys():
   # print(lanches)
#usando o values() aparece oq esta dentro (ex hamburguer)
#for lanche in cardapio.values():
   # print(lanche)
#usando o items() ele pega tudo (tipo keys+values)
# for Lanches in cardapio.items():
#     print(Lanches)

'''Exercício 3'''

# Crie um dicionário chamado estoque_frutas 
# com algumas frutas e suas quantidades (ex: "banana": 12, "maça": 5).
# Peça para o usuário digitar o nome de uma fruta
# # Utilizando a palavra-chave in, 
# verifique se a fruta digitada existe no dicionário. Se existir,
# exiba a quantidade disponível. Se não existir, 
# exiba uma mensagem dizendo: "Fruta não encontrada no estoque". 

# estoque_frutas = {
#                 "banana": 12,
#                 "maca": 5,
#                 "ameixa": 10,
#                 "laranja": 8
#                 }
# Fruta = input("Digite uma fruta: ").lower() #fica td minusculo
# if Fruta in estoque_frutas:
#     print(f"Temos {estoque_frutas[Fruta]} unidades de {Fruta} no estoque.")
# else:
#     print("Não temos essa fruta no estoque!")

'''Exercício 4'''

# Crie um dicionário com o nome de 4 alunos e suas respectivas notas 
# finais (ex: "Mariana": 8.5).
# Utilizando o método .items() e um laço for, 
# percorra o dicionário e imprima uma mensagem personalizada 
# para cada um, no formato: "O aluno(a) X tirou nota Y."

# notas_alunos ={
#              "Andre": 9,
#              "Sophia": 10,
#              "Eloisa": 7,
#              "Mateus": 6
#             }

# for aluno, notas in notas_alunos.items():
#     print(f"A nota de {aluno} foi {notas}")

'''Exercício 5'''

# Média de Alunos (Dicionário com Listas):
# Crie um dicionário onde as chaves são os nomes de 3 alunos e
# os valores são listas contendo 3 notas de cada um. 
# Escreva um código que percorra esse dicionário e 
# exiba o nome de cada aluno seguido da sua média final.

# media_alunos = {
#                 "Mariana":[9, 8, 10],
#                 "Pedro":[8, 10, 9],
#                 "Luis":[7, 6, 5]
#                 }
# for aluno, nota in media_alunos.items():
#     media = sum(nota)/len(nota)
#     print(f"A nota de {aluno} foi {media}")
