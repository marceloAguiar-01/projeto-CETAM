#D006 – Ler um número e mostrar dobro, triplo e raiz quadrada

data = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D006'

print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )


print('_'*56)
print('COD 1\n')

while True:

    entrada = input('Para saber dobro, triplo e raiz quadradade um número: ')
   
    try:
        num = int(entrada)
        break
    except ValueError:
        print('Entrada invalida. Use números, ex: 7, 5, 8')
        

print(f'\nSeu dobro é {num*2} e seu triplo é {num*3} e sua raiz quadrada é {num**0.5:.2f}!\n')
print('_'*56)
print('COD 2\n')

dobro = num * 2
triplo = num * 3
raiz_quadrada = num ** 0.5


print(f'O número digitado foi {num}\n')
print(f'Seu dobro é {dobro}')
print(f'Seu triplo é {triplo}')
print(f'Seu raiz quadrada é {raiz_quadrada:.2f}')
print('_'*56)


'''
Código 1 → cálculo na hora, ideal para algo simples e rápido.
Código 2 → armazena resultados, melhor para quando os valores serão usados mais de uma vez ou quando quer deixar o código mais legível.
'''
