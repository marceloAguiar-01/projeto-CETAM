# Alternativa (A)

def alternativaA (respostaA, resposta_correta):
    respostaA = respostaA.lower().strip()
    
    if respostaA == resposta_correta:
        print('\nResposta correta!')
           
    elif respostaA.lower() in ['a','b', 'c', 'd']:
        print('\nResposta errada!')
        print(f'\nResposta correta! É a: {resposta_correta.upper()}')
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

resposta_correta = 'a'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)


# Quiz 2 Alternativa (B)
print('='*30)
print("Quiz 2:, 3 + 4 * 2\n")
print('='*30)

print("A. 14")
print("B. 11")
print("C. 10")
print("D. 7")

resposta_correta = 'b'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)

# Quiz 3 Alternativa (C)
print('='*30)
print("Quiz 3: , [1, 2] * 2\n")
print('='*30)

print("A. [1, 2, 2]")
print("B. [2, 4]")
print("C. [1, 2, 1, 2]")
print("D. Erro")

resposta_correta = 'c'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)


       
# Quiz 4 Alternativa (B)
print('='*30)
print("'Quiz 4:', True * 5")
print('='*30)

print("A. True")
print("B. 5")
print("C. 1")
print("D. Erro")

resposta_correta = 'b'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)


# Quiz 5 Alternativa (C)
print('='*30)
print("s = 'Python'")
print("'Quiz 5:', type(Python)")
print('='*30)

print("A. int")
print("B. float")
print("C. str")
print("D. Erro")

resposta_correta = 'c'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)

# Quiz 6 Alternativa (c)
print('='*30)
print("'Quiz 6:', 9 // 2")
print('='*30)

print("A. 4.5")
print("B. 5")
print("C. 4")
print("D. Erro")
      
resposta_correta = 'c'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)



# Quiz 7 Alternativa (b)
print('='*30)
print("name = 'Python'")
print("'Quiz 7:', name[1:4]")
print('='*30)

print("A. pyt")
print("B. yth")
print("C. ytho")
print("D. tho")
      
resposta_correta = 'b'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)



# Quiz 8 Alternativa (d)
print('='*30)
print("def saudacao(name='World'):")
print("'Quiz 8:', 'Hello', name)")
print("greet()")
print('='*30)

print("A. Hello")
print("B. Hello World")
print("C. Erro")
print("D. Nenhum\n")
      
resposta_correta = 'd'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)


  
# Quiz 9 Alternativa (A)
print('='*30)
print("Quiz 9:", True and False or True)
print('='*30)

print("A. True")
print("B. False")
print("C. Nenhum")
print("D. Erro")

resposta_correta = 'a'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)


# Quiz 10 Alternativa (B)
print('='*30)
print("a, b = 3, 4")
print("a, b = b, a")
print("'Quiz 10:', a, b")
print('='*30)

print("A. 3 4")
print("B. 4 3")
print("C. 7 7")
print("D. Erro")

resposta_correta = 'b'
resposta_usuario = input('Resposta a, b, c ou d, digite sua resposta: ').strip()
alternativaA( resposta_usuario,resposta_correta)
