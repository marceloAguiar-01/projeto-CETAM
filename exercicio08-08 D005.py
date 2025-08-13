#D005

data = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D005'

print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )
print('='*40)
print('COD 1')
print('='*40)

num = int(input('Digite  um  número para saber o seu sucessor e o antecessor: '))
print(f'Seu sucessor é: {num+1}\nseu antecessor é: {num-1}!')

print('='*40)
print('COD 2')
print('='*40)

antecessor = num - 1
sucessor = num + 1

print(f'O número digitado foi {num}')
print(f'Seu sucessor é {sucessor}')
print(f'Seu antecessor é {antecessor}')

print('='*40)

'''

Faz o cálculo diretamente dentro do print.
Não guarda o resultado em variáveis (sucessor e antecessor), calculando no momento da exibição.
É mais curto e direto mas se precisar reutilizar o resultado depois, terá que recalcular.
   Vantagem: Código mais rápido de escrever.
   Desvantagem: Menos organizado se precisar usar os valores mais vezes.

Guarda o antecessor e o sucessor em variáveis.
Mais organizado e legível.
Útil se você precisar dos valores em vários lugares do código.
   Vantagem: Facilita a manutenção e reutilização.
   Desvantagem: Mais linhas de código.

Código 1 → cálculo na hora, ideal para algo simples e rápido.
Código 2 → armazena resultados, melhor para quando os valores serão usados mais de uma vez ou quando quer deixar o código mais legível.
   
Lê um número inteiro (int(input(...))).
Calcula o sucessor (num + 1).
Calcula o antecessor (num - 1).
Exibe formatado usando f-string.
'''
