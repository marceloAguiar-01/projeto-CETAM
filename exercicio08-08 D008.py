#D008 – Converter metros em centímetros e milímetros
ata = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D008'
print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )


medida = float(input('Digite a medida em metros para converter: '))
print(f'Você digitou {medida} mt, essa medida equivale a {medida*100} cm, o que equivale a {medida*1000} mm!')
