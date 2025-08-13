#D009 – Mostrar a tabuada (1 a 10) de um número


data = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D009'

print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )

#COD 1 usando o while
print('='*40)

num = int(input("Digite um número para ver a tabuada: "))

#Imprime a multiplicação do número digitado num pelo contador i.
#Depois incrementa i (i += 1) para passar para o próximo número.

i = 1
while i <= 10:
    print(f"{num} x {i} = {num * i}")
    i += 1
print('='*40)

#Imprime o resultado da divisão de num por i.
#(num / i):.2f} imprime o resultado com duas casas decimais (exemplo: 5 / 2 = 2.50).

print('='*40)
i = 1
while i <= 10:
    print(f"{num} / {i} = {(num / i):.2f}")
    i += 1
print('='*40)

#Imprime o resultado da soma de num por i.

print('='*40)
i = 1
while i <= 10:
    print(f"{num} + {i} = {num + i}")
    i += 1
print('='*40)

##Imprime o resultado da subtração de num por i.

print('='*40)
i = 1
while i <= 10:
    print(f"{num} - {i} = {num - i}")
    i += 1
print('='*40)

'''
#COD 2 usando o for

for i in range(1, 11):
    print(f'{num}x{i}={num*i}\n')
    

i=1
Aqui você inicializa uma variável i com valor 1.

while i <= 10:
Começa um laço de repetição que vai continuar enquanto a condição i <= 10 for verdadeira.
Enquanto i for menor ou igual a 10, o bloco abaixo será executado.
Quando i ficar maior que 10, o laço termina.

i += 1
Incrementa i em 1.

Ou seja, i = i + 1.

Isso é importante para que o laço não fique infinito, pois a condição i <= 10
vai parar de ser verdadeira quando i passar de 10.

range gera uma sequência de números inteiros.
range(1, 11)
range(início, fim)

O for faz o código repetir.
O range(1, 11) gera os números de 1 a 10.
A variável i recebe cada número da sequência a cada repetição.
'''
