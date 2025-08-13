#D004
print('CABEÇALHO PADRÃO')

data = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D004'
print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )

a = 3
b = 7

print(a + b)

print(f'\nA soma de {a} + {b} = {a + b}\n')

print('=== Analisando o valor ===\n')
print(f'Tipo primitivo de a: {type(a)}')
print(f'Tipo primitivo de b: {type(b)}\n')

#Converter para string para aplicar os métodos .is...
a_str = str(a)
print(f'Só tem espaços? {a_str.isspace()}')
print(f'É um número? {a_str.isnumeric()}')
print(f'É alfabético? {a_str.isalpha()}')
print(f'É alfanumérico? {a_str.isalnum()}')
print(f'Está em maiúsculas? {a_str.isupper()}')
print(f'Está em minúsculas? {a_str.islower()}')
print(f'Está capitalizado? {a_str.istitle()}\n')


b_str = str(b)
print(f'Só tem espaços? {b_str.isspace()}')
print(f'É um número? {b_str.isnumeric()}')
print(f'É alfabético? {b_str.isalpha()}')
print(f'É alfanumérico? {b_str.isalnum()}')
print(f'Está em maiúsculas? {b_str.isupper()}')
print(f'Está em minúsculas? {b_str.islower()}')
print(f'Está capitalizado? {b_str.istitle()}')

'''
Como funciona:
    
type(valor) → Mostra o tipo da variável.

isspace() → True se só tiver espaços.
isnumeric() → True se for apenas números.
isalpha() → True se for só letras.
isalnum() → True se for letras ou números misturados.
isupper() → True se estiver tudo em maiúsculas.
islower() → True se estiver tudo em minúsculas.
istitle() → True se cada palavra começar com letra maiúscula.
'''
