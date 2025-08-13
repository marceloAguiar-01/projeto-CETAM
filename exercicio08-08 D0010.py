#D010 – Calcular quantos dólares é possível comprar (cotação: R$3,27)

ata = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D0010'

print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )

cotacao =3.27

reais = float(input('Digite o valor em reais que você tem: R$ '))

dolares = reais / cotacao

print(f'Com R$ {reais:.2f} você pode comprar US$ {dolares:.2f}')


