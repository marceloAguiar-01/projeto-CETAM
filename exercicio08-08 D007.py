#D007 – Ler duas notas, calcular e mostrar a média (atenção à ordem de precedência)

data = '08/08/2025'
aluno = 'Marcelo Aguiar de Barros'
atividade = 'D007'

print('CETAM - CENTRO DE EDUCAÇÃO TECNOLÓGICA DO AMAZONAS')
print('CURSO: DESENVOLVIMENTO DE SISTEMA')
print('COMPONENTE: LINGUAGEM DE PROGRAMAÇÃO')
print('DATA: ',data, )
print('PROFESSOR: MICHALES CAMURÇA')
print('ALUNO: ', aluno, )
print('ATIVIDADE: ',atividade, )


print('COD 1\n')

nota1, nota2 = map(float,input('Digite 1º e 2º nota com espaço entere elas: ').replace(',', '.').split())
print(f"A média é {(nota1 + nota2) / 2:.1f}")


print('COD 2\n')

media = (nota1 + nota2)/2

if media <= 5:
    print('Você não conseguiu a média, você não passou, se esforce mais e tente novamente!') 
elif media == 6 or media < 8:
    print('Você passou, continue se esforsando para melhorar cada vez mais!')
else :
    print('Parabens você passou com uma boa média, continue assim!\n')
    
'''
print('COD 3\n')
print('Codigo robusto melhor desempenho contra erros!')

while True:
    entrada = input('Digite 1ª e 2ª nota (separe por espaço): ').replace(',', '.').split()
    if len(entrada) != 2:
        print('Por favor, digite duas notas separadas por espaço.')
        continue
    try:
        nota1, nota2 = map(float, entrada)
        break
    except ValueError:
        print('Entrada inválida. Use números, ex: 7.5 8.0')

media = (nota1 + nota2)/2
print(f'A média é: {media:.1f}')
if media <= 5:
    print('Você não conseguiu a média, você não passou, se esforce mais e tente novamente!') 
elif media == 6 or media < 8:
    print('Você passou, continue se esforsando para melhorar cada vez mais!')
else :
    print('Parabens você passou com uma boa média, continue assim!')
'''

#while True:
'''
Inicia um loop infinito, que vai continuar executando até encontrar um break.
este laço é usado para garantir que o usuário digite os dados corretos.
'''

#.replace(',', '.')
'''
substitui todas as vírgulas por pontos na string digitada.
Isso é importante porque o Python reconhece números decimais com ponto, e não vírgula.
Exemplo: "7,5 8,0" vira "7.5 8.0".
'''
#.split()

'''
Divide a string em uma lista, separando os valores onde há espaço.
Resultado: ['7.5', '8.0'].
'''

#map(float, entrada)
'''
aplica float em cada elemento da lista entrada.
'''
#nota1, nota2 =
'''
desempacota os dois valores convertidos em variáveis
'''
#ValueError
'''
Ocorre quando uma conversão ou operação recebe um valor inválido.
Exemplo: tentar converter "abc" para número.
'''
#except
'''
Você pode tratar diferentes erros de formas diferentes:
except ValueError:
    print("Valor inválido! Digite um número inteiro.")
except ZeroDivisionError:
    print("Não pode dividir por zero!")
except IndexError:
    print("Número fora do intervalo da lista.")
'''


