#D012 – Calcular preço com 5% de desconto

ata = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D0012'
print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )



preco = input('Insira o valor a ser pago $: ')
print(f'O valor com desconto de 5% será de $:{float(preco) - float(preco)*0.05:.2f}')

preco = input('Insira o valor a ser pago $: ')
preco = float(preco)
desconto = preco*0.05
total = preco - desconto
print(f'O valor com desconto de 5% sera de $:{float(total)}')


