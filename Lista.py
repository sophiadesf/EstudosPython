''' Exercício 1'''

# Crie uma lista com 5 cores diferentes. 
# Escreva um programa que imprima a lista original e, em seguida, 
# exiba a lista completamente invertida
# (o último elemento se torna o primeiro, e assim por diante)

# Cores = ["Azul", "Amarelo", "Verde", "Vermelho", "Rosa"]
# print(Cores)

# Cores.reverse()
# print(Cores)

# Agora, sem utilizar o reverse

# Cores = ["Azul", "Amarelo", "Verde", "Vermelho", "Rosa"]
# print(Cores)
# Cores_Invertidas = []
# for i in range (1,6):
#     Cores_Invertidas.append(Cores [-i])
#     print(Cores_Invertidas)

'''Exercício 2'''

#Dada uma lista de números inteiros de 1 a 15, 
#utilize um laço de repetição para gerar uma nova lista
#contendo apenas os números que são pares.

# Num = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
# Num_Par = []
# for i in Num:
#     if i %2 == 0:
#       Num_Par.append(i) 
# print(f"Os números pares dentro de 1 à 15 são: {Num_Par}")

'''Exercício 3'''

# Peça para o usuário digitar 5 notas de um aluno e 
# armazene-as em uma lista. Ao final, o programa deve exibir:
# -A maior nota.
# -A menor nota.
# -A média aritmética de todas as notas.

# notas = []
# for i in range (5):
#     nota = float(input("Digite 5 notas: "));
#     notas.append(nota)
# print(f"As notas digitadas são: {notas}")

# maior = max(notas)
# menor = min(notas)
# media  = sum(notas)/len(notas)

# print(f"A maior nota foi {maior}, a menor {menor} e a média foi {media}")

'''Exercício 4'''

# Imagine que você tem uma lista de compras com itens duplicados: 
# ['arroz', 'feijão', 'arroz', 'macarrão', 'carne', 'feijão', 'suco']. 
# Escreva um código que remova todos os elementos repetidos, 
# deixando apenas uma ocorrência de cada item na lista.

# comida = ['arroz', 'feijão', 'arroz', 'macarrão', 'carne', 'feijão', 'suco']
# print(comida)
# comida_sem_repeticao = list(set(comida))
# print(comida_sem_repeticao)


'''Exercício 5'''

# Intercalando Listas: Dadas duas listas de mesmo tamanho, 
# por exemplo, 
# lista_A = [1, 2, 3] e lista_B = ['a', 'b', 'c'], 
# crie uma terceira lista que intercale os elementos de ambas 
# (o resultado deve ser [1, 'a', 2, 'b', 3, 'c']).

# lista_A = [1,2,3]
# print(lista_A)
# lista_B = ['a','b','c']
# print(lista_B)
# lista_C = []

# for i in range (len(lista_A)):
#     lista_C.append(lista_A[i])
#     lista_C.append(lista_B[i])
# print(lista_C)