#D013 – Calcular salário com 15% de aumento

ata = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D0013'
print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )

#COD 1
salario = float(input('Digite o salario aser calculado: \n'))

aumento = salario*1.15
print(f'Seu salario com aumento de 15% sera de: {salario} + 15% = {float(aumento):.2f}')

#COD 2


salario = float(input('Digite o salario aser calculado: \n'))

print(f'Seu salario com aumento de 15% sera de: {salario} + 15% = {salario*1.15:.2f}')







'''
preco = input('Insira o valor a ser pago $: ')
print(f'O valor com desconto de 5% será de $:{float(preco) - float(preco)*0.05:.2f}')

preco = input('Insira o valor a ser pago $: ')
preco = float(preco)
desconto = preco*0.05
total = preco - desconto
print(f'O valor com desconto de 5% sera de $:{float(total)}')

'''
