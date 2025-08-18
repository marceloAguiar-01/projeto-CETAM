'''
#Idade

idade = int(input('Digite sua idade: '))

if idade>= 18:

    print('Maior de idade')

else:
    print('Menor de idade')
'''
#quiz
# Alternativa (A)

def alternativaA (respostaA):
               
    if respostaA.lower() == 'a':
        print('\nResposta correta!')
           
    elif respostaA.lower() in ['b', 'c', 'd']:
        print('\nResposta errada!')
        print('\nResposta correta! É a: A')
    else:
        print("Opção inválida!")

#Alternativa (B)

def alternativaB (respostaB):
    
    if respostaB.lower() == 'b':
        print('\nResposta correta!')
    elif respostaB.lower()in ['a','c','d']:
        print('\nResposta errada!')
        print('\nResposta correta! É a: B')
    else:
        print("Opção inválida!")

#Alternativa (C)

def alternativaC (respostaC):
   
    if respostaC.lower() == 'c':
        print('\nResposta correta!')
    elif respostaC.lower() in ['a','b','d']:
        print('\nResposta errada!')
        print('\nResposta correta! É a: C')
    else:
        print("Opção inválida!")

#Alternativa (D)

def alternativaD (respostaD):

    if respostaD.lower() == 'd':
        print('\nResposta correta!')
    elif respostaD.lower () in ['a','b','c']:
        print('\nResposta errada!')
        print('\nResposta correta! É a: D')
    else:
        print("Opção inválida!")


# Quiz 1 Alternativa (A)
print('='*30)
print("Quiz 1:, type('5')\n")
print('='*30)

print("A. <class 'int'>")
print("B. <class 'str'>")
print("C. <class 'float'>")
print("D. Erro\n")

respostaA =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA(respostaA)

# Quiz 2 Alternativa (B)
print('='*30)
print("Quiz 2:, 3 + 4 * 2\n")
print('='*30)

print("A. 14")
print("B. 11")
print("C. 10")
print("D. 7")

respostaB =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaB(respostaB)


# Quiz 3 Alternativa (C)
print('='*30)
print("Quiz 3: , [1, 2] * 2\n")
print('='*30)

print("A. [1, 2, 2]")
print("B. [2, 4]")
print("C. [1, 2, 1, 2]")
print("D. Erro")

respostaC =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaC(respostaC)


       
# Quiz 4 Alternativa (B)
print('='*30)
print("'Quiz 4:', True * 5")
print('='*30)

print("A. True")
print("B. 5")
print("C. 1")
print("D. Erro")

respostaB =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaB(respostaB)


# Quiz 5
print('='*30)
print("s = 'Python'")
print("'Quiz 5:', type(Python)")
print('='*30)

print("A. int")
print("B. float")
print("C. str")
print("D. Erro")

respostaC =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaC(respostaC)

# Quiz 6
print('='*30)
print("'Quiz 6:', 9 // 2")
print('='*30)

print("A. 4.5")
print("B. 5")
print("C. 4")
print("D. Erro")
      
respostaC =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaC(respostaC)

# Quiz 7
print('='*30)
print("name = 'Python'")
print("'Quiz 7:', name[1:4]")
print('='*30)

print("A. pyt")
print("B. yth")
print("C. ytho")
print("D. tho")
      
respostaB =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaB(respostaB)

# Quiz 8
print('='*30)
print("def saudacao(name='World'):")
print("'Quiz 8:', 'Hello', name)")
print("greet()")
print('='*30)

print("A. Hello")
print("B. Hello World")
print("C. Erro")
print("D. Nenhum\n")
      
respostaD =input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaD(respostaD)
'''    
# Quiz 9
print("Quiz 9:", True and False or True)
A. True
B. False
C. Nenhum
D. Erro

# Quiz 10
a, b = 3, 4
a, b = b, a
print("Quiz 10:", a, b)
A. 3 4
B. 4 3
C. 7 7
D. Erro
'''
