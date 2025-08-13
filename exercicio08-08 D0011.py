#D011 – Calcular área de uma parede e quantidade de tinta (1L → 2m²)

ata = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D0011'
print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )


num1, num2 = map(float,input('Insira a medida da parede com espaço entre as medidas: ').split())
print(f'Sera preciso de {num1*num2} litros de tinta para pintar esta parede!')
