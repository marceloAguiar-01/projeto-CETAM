#listas
# 
frutas = ['Banana', 'Laranja', 'Maçã', 'Tomate']
print(frutas[1]) # retorni indice[1]= Laranja

#print(frutas[4]) #erro

nomes = ['Paulo', 'Fernanda', 'Danilo']
primeiro_nome = nomes[0] #guarda cópia do primeiro elemento da lista 
print(primeiro_nome) #exibe Paulo
sobrenomes = ['Silva', 'Medeiro', 'Cruz']
#abaixo exemplo de operação que utiliza alguns elementos das listas
primeiro_nome_completo = nomes[0] + ' ' + sobrenomes[0] 
print(primeiro_nome_completo) #exibe Paulo Silva

nomes = ['Paulo', 'Fernanda', 'Danilo']
nomes[2] = 'Laila' #altera terceiro elemento (nesse caso último)
print(nomes) #exibe ['Paulo', 'Fernanda', 'Laila']
nomes[-1] = 'Maitê' #altera último elemento
print(nomes) #exibe ['Paulo', 'Fernanda', Maitê]

#Verifique o código a seguir, onde executamos duas vezes a 
# instrução nums.append(), que serve justamente para inserir
#  um valor passado como argumento (dentro dos parênteses)
#  ao final da lista chamada nums. Desta forma, a execução
#  do print(numeros) ao final do código exibe: [10, 20, 11, 7]

nums = [10, 20] #cria lista com dois elementos
nums.append(11) #adiciona o valor 11 ao final da lista numeros
nums.append(7) #adiciona o valor 7 ao final da lista numeros
print(nums)


#Outra forma de inserir valores (de qualquer tipo) em listas é usando o .insert() após o 
# nome da lista, mas este método (essa "função") espera dois argumentos entre parênteses, 
# o primeiro é o índice (a posição) a ser inserido o valor, e o segundo é o valor em si.
#  Observe o exemplo de código abaixo e seus comentários para compreender melhor essa nova ferramenta.

numeros = [10, 20] #cria lista com dois elementos
numeros.insert(0, 5) #insere valor 5 no índice 0, desloca demais valores para a direita
print(numeros) #exibe [5, 10, 20]
numeros.insert(10, 33) #tenta inserir em índice maior que lista, o que acaba inserindo ao final
print(numeros) #exibe [5, 10, 20, 33]numeros.insert(2, 7) #insere valor 7 no índice 2, desloca demais valores para a direita
numeros.insert(2, 7) #insere valor 7 no índice 2, desloca demais valores para a direita
print(numeros) #exibe [5, 10, 7, 20, 33]


lista = ['eu', 'tu', 'ele', 'nós'] #cria lista com quatro elementos
lista.pop() #remove o último elemento
print(lista) #exibe ['eu', 'tu', 'ele']
lista.pop(1) #remove o segundo elemento, no índice 1
print(lista) #exibe ['eu', 'ele']


lista1 = [] #cria uma lista vazia
print('Tamanho da lista:', len(lista1)) #exibe 'Tamanho da lista: 0
lista1.append('teste') #adiciona um elemento à lista1
print('Tamanho da lista:', len(lista1)) #exibe 'Tamanho da lista: 1
lista2 = ['a', 'b', 'c', 'd', 'e'] #cria uma lista com 5 elementos
tamanho = len(lista2) #armazena tamanho atual da lista2 em uma variável
print('Tamanho da lista:', tamanho) #exibe 'Tamanho da lista: 5


impares = [1, 3, 5, 7, 9, 7] #cria uma lista com 6 elementos do tipo inteiro
indice = impares.index(7) #retorna 3, que é o índice do primeiro valor 7 encontrado nesta lista

lista = ['teste', 123, 44.44]
elemento = 'teste'
if elemento in lista: #resultará em True
    print('O elemento', elemento, 'EXISTE na lista')
else:
    print('O elemento', elemento, 'NÃO existe na lista')
elemento = 'abc' #segundo teste
if elemento in lista: #resultará em False
    print('O elemento', elemento, 'EXISTE na lista')
else:
    print('O elemento', elemento, 'NÃO existe na lista')
'''
Lembrando que operadores normalmente podem ser combinados para gerar expressões, outra forma comum de uso do operador "in" é combinando-o com operador "not", gerando então a expressão "not in", que resulta em True justamente se o elemento NÃO estiver presente na lista em questão.

Também vou mencionar de forma breve mais alguns métodos interessantes:

.clear() - apaga todos os elementos da lista, deixando-a vazia
.reverse() - inverte a ordem dos elementos, os últimos elementos se tornam os primeiros e vice-versa
.sort() - ordena os elementos, do menor para o maior
'''


vogais = ['a', 'e', 'i', 'o', 'u']
vogais.clear() #limpa a lista, remove todos os elementos
print(vogais) #exibe []
nums = [10, 5, 12, 7, 3, 15]
nums.reverse() #inverte a ordem, a posição, dos elementos
print(nums) #exibe [15, 3, 7, 12, 5, 10]
nums.sort() #ordena lista de forma crescente
print(nums) #exibe [3, 5, 7, 10, 12, 15] 

'''
nome_da_lista[2:5] – Cria cópia dos elementos nos índices 2, 3 e 4
nome_da_lista[:5] – Cria cópia dos elementos desde o índice 0 até o índice 5 (sem incluir o 5), ou seja, índices 0, 1, 2, 3 e 4
nome_da_lista[3:] – Cria cópia dos elementos a partir do índice 3 até o último índice, até o final dessa lista
nome_da_lista[:] – Cria cópia da lista inteira, do elemento a primeiro índice até o elemento associado ao último índice

nome_da_lista[2:15:3] – Cria cópia dos elementos nos índices 2, 5, 8, 11 e 14
nome_da_lista[3:8:2] – Cria cópia dos elementos nos índices 3, 5 e 7
nome_da_lista[::2] – Cria cópia dos elementos nos índices 0, 2, 4, 6... e assim por diante incluindo todos os índices pares até o final da lista
nome_da_lista[::] - Cria cópia de toda a lista
'''





