A estrutura while está presente em Python e em muitas outras linguagens, funcionando de forma similar em todas elas: permite a repetição de um bloco de código enquanto uma condição estiver sendo satisfeita.

Por isso, em sua sintaxe, sempre precisamos dessas duas partes: a condição (algo que seja ou se resolva em True ou False), e o bloco de código a ser repetido. Observe o exemplo abaixo demonstrando essa sintaxe:

contador = 1 #cria variável contador com valor 1
while contador 5: #enquanto contador for menor que 5, repete bloco
    print(contador)
    contador = contador + 1
print('Fim do programa')
Perceba que na segunda linha deste exemplo temos a estrutura while. Ao seu lado direito, há uma expressão que utiliza um operador relacional que já vimos, o (menor), que resultará em True ou False ao ser resolvido, e ao final da linha o sinal : (dois pontos). Já as duas linhas seguintes, a terceira e a quarta, estão alinhadas um pouco mais à direita do que a linha que contém o while, e esse espaçamento significa justamente que elas compõem o bloco de instruções a ser repetido, elas estão "dentro" desse while. Essa é a explicação da sintaxe, da forma de escrever, agora vamos ao comportamento.

A palavra "while" em inglês significa "enquanto", e seu comportamento é explicado quase que como uma tradução mesmo: "Enquanto a condição for verdadeira, executa o bloco de instruções a seguir". Isso quer dizer que, assim como na estrutura "if" que já conhecemos, as instruções abaixo da condição que são alinhadas mais à direita serão ignoradas caso a condição seja falsa! Mas diferentemente do "if", que simplesmente executava as instruções no máximo uma vez (caso a condição se provesse verdadeira), no while elas são executadas e então o programa VOLTA sua execução para a linha que testa a condição, ao invés de seguir para a linha seguinte. E caso ela continue verdadeira, executa novamente o bloco, e VOLTA, até que a condição se torne falsa.

Tente perceber esse comportamento no código apresentado no último exemplo. Se puderes executá-lo, melhor ainda! Entenda como na primeira vez que a linha contendo while é executada, a condição testada é verdadeira, já que que a variável 'contador' acabou de ser criada na linha anterior e possui valor 1, que é menor que 5. Então as duas linhas na sequência do código são executadas, exibindo o valor da variável na tela, e aumentando este valor em uma unidade. Então a execução VOLTA para a segunda linha, e testa novamente a condição, que continua verdadeira pois agora a variável 'contador' apresenta o valor 2. Novamente o print() e o incremento são executados, e agora a variável possui valor 3. A execução volta para a segunda linha do código e resolve novamente a condição, que novamente resulta em True, disparando mais uma vez a execução das duas linhas do bloco... que assim se repete, exibindo o valor na tela e o aumentando até que ele atinja o valor 5. Quando a variável chega neste valor, e a execução testa novamente a condição (contador 5) finalmente ocorre o valor False, o que encerra então esse laço (loop) de repetição, seguindo para execução da última instrução do código. Sendo assim, esse é o resultado exibido no terminal:

1
2
3
4
Fim do programa
Vamos analisar mais alguns exemplos antes de seguir adiante, porque vale a pena compreender muito bem esta estrutura de repetição!

O próximo exemplo de código é parecido com o anterior, mas a contagem é feita de forma decrescente, e envolve mais uma variável.

cont = 10 #cria variável de controle, iniciando com valor 10
min = 1 #cria variável que representa limite inferior, com valor 1
while cont = min: #repete enquanto uma variável for maior ou igual à outra
    print(cont, end="... ") #exibe variável de controle
    cont = cont - 1 #reduz seu valor em um
print('Foguete lançado!') #mensagem final
O resultado da execução deste último exemplo seria a exibição do seguinte conteúdo no terminal (utilizando somente uma linha pois repare que configuramos o argumento 'end' da função print(), conforme aprendemos no curso anterior):

10... 9... 8... 7... 6... 5... 4... 3... 2... 1... Foguete lançado!
Mas laços de repetição (ou loops) não necessariamente precisam envolver contagem, desde que haja uma condição e uma forma dessa condição ser satisfeita e também interrompida. Para exemplificar isso, segue mais um exemplo de código, dessa vez envolvendo o tópico que estávamos discutindo no capítulo anterior, listas!

tarefas = ['Organizar', 'Investir', 'Ler']
while len(tarefas) 0: #Enquanto comprimento da lista é maior que zero, ou seja, enquanto a lista ainda tem elementos
    print(tarefas[0]) #Exibe o primeiro elemento, do índice 0
    tarefas.pop(0) #Remove o primeiro elemento
Compreenda como neste exemplo manipulamos uma lista, exibindo e removendo elementos, e testando o seu tamanho ou comprimento usando a função len() para determinar a condição de parada do laço. Caso executem este código, verão no terminal a seguinte saída:

Organizar
Investir
Ler
Este código ainda poderia ser melhorado pois, resgatando o conhecimento trabalhando nos capítulos anteriores sobre como alguns valores são considerados equivalentes a True e False em condições lógicas, poderíamos substituir while len(tarefas) > 0: por simplesmente while tarefas:

Por fim, no próximo exemplo quero mostrar pra vocês que nem sempre poderemos prever a quantidade de vezes que um laço while se repetirá. Busque compreender e, se possível, executar o código a seguir:

digitado = input('Digite o número 0 e pressione Enter para encerrar o programa:')
while digitado!='0':
    print('Você não quis encerrar o programa! Que rebeldia... gostei!')
    digitado = input('Digite o número 0 e pressione Enter para encerrar o programa:')
print('Programa encerrado')
Neste código, o resultado da condição de controle da repetição depende do dado digitado pelo usuário. Caso ele digite qualquer coisa diferente (!=) do número zero (no tipo string), o programa exibe uma mensagem e pede que ele digite novamente. Ou seja, quem definirá a quantidade de repetições será o usuário, e essa quantidade poderá variar entre uma execução e outra, podendo inclusive ser infinita!




###### LAÇOS INFINITOS ######


Finalizamos o subcapítulo anterior com um código que poderia se repetir infinitamente, mas por uma opção de forma de uso do seu usuário. Pode ser indesejado permitir essa repetição infinita, e o código a seguir demonstra um exemplo de solução para remover essa possibilidade.

dig = input('Digite o número 0, você tem 3 tentativas:')
tent = 3 #número de tentativas permitidas
while (dig != '0') and (tent > 1): #monitora o que foi digitado e também número de tentativas para decidir se encerra o laço
    print('Você não obedeceu! Que coisa!')
    tent = tent - 1
    dig = input('Digite o número 0, você tem '+str(tent)+' tentativas:')
if tent > 1: #Significa que o laço encerrou antes de esgotar as tentativas
    print('Muito bem!')
else:
    print('Tentativas esgotadas...')
Entretanto, há uma forma muito mais grave de repetição infinita, que é aquela não causada pelo usuário, mas por um erro do(a) desenvolvedor(a)! Essa situação ocorre quando a condição de parada, a condição testada no laço, nunca se torna falsa. O código a seguir exemplifica uma destas situações de loop infinito causado por erro de codificação.

contador = 0
while contador >= 0: 
print(contador)
contador = contador + 1 
Neste exemplo, o valor da variável apenas aumenta a cada repetição, e como a condição testa se seu valor é maior que zero, teoricamente nunca ocorrerá um valor negativo capaz de encerrar o laço.

(Eu escrevi "teoricamente" pois não há memória infinita, qualquer que seja o dispositivo computador escolhido, e como neste exemplo o valor da variável somente aumenta, em algum momento a não será possível armazená-lo, o que poderá causar outros tipos de erros que encerrem a execução do programa.)

Este tipo de código, que se repete infinitamente e muito rapidamente, sem interação com o usuário, normalmente não é intencional, e sim criado por algum engano do(a) desenvolvedor(a), por exemplo, pela confusão entre os operadores relacionais (maior '>' e menor '<'). Inclusive, quem executar este exemplo localmente e não em uma plataforma online, provavelmente perceberá uma certa lentidão na máquina, dado o grande volume de operações e repetições acontecendo, o que exige muito do processador, mas neste caso, sem um objetivo válido/interessante para todo este esforço. Ou seja, se formos um pouco mais rígidos, este pequeno código poderia até ser considerado um programa malicioso (que se tivesse capacidade de se espalhar seria um vírus!). Portanto, redobre seus cuidados para evitar loops infinitos nas estruturas de repetição, e caso um deles ocorra sem querer, lembre-se que normalmente a combinação de teclas CTRL+C é aceita como comando para encerrar esta execução que não teria fim.




#######################################

3.4 Break e continue
Condições de conclusão
As instruções break e continue são bastante relacionadas a laços em Python, tanto que somente podem ser usadas dentro de uma estrutura de repetição, ou causam um erro de execução no programa.

A palavra "break" em inglês significa "quebra" ou "freio". A instrução break em Python serve para encerrar o laço de repetição e seguir para a próxima instrução, não importando a situação das condições ou variáveis de controle deste laço. Este comportamento está ilustrado no exemplo de código a seguir.

while True: #loop infinito
d = input('Digite 1 e pressione Enter: ')
if d == '1': #Se foi digitado o número pedido
    break #encerra o laço while
print('Obrigado')
O exemplo anterior começa com uma linha bastante peculiar: que define um laço de repetição do tipo while inserindo a literal True (verdadeiro) como condição fixa, ou seja, basicamente cria um loop infinito intencionalmente, já que esta condição não é capaz de encerrar o laço pois nunca resultará em False. Entretanto, dentro do bloco de instruções repetido neste laço há uma instrução break, capaz de encerrá-lo caso seja executada (o que ocorrerá apenas se o usuário digitar o número 1 conforme pedido).

O uso da instrução break para encerrar laços de repetição é opcional, dependendo da preferência do(a) desenvolvedor(a) ou das normas da empresa, sendo possível chegar a implementações com comportamento similar mesmo sem usá-lo, apenas manipulando cuidadosamente as condições lógicas envolvidas. O exemplo a seguir demonstra uma forma para chegar ao mesmo comportamento do exemplo anterior, mas sem usar o break.

d = '0' #valor inicial diferente de 1
while d != '1':
    d = input('Digite 1 e pressione Enter: ')
print('Obrigado')
Por mais curioso que possa parecer, em Python, a estrutura de repetição while também aceita uma cláusula else, da mesma forma que a estrutura if. Abaixo está um exemplo de código válido, demonstrando essa sintaxe.

denovo = True
while denovo:
    op = input('Digite s para repetir:')
    if op != 's':
    denovo = False
else:
    print('Repetição encerrada')
A instrução ou bloco de instruções associado à cláusula "else" é executada no momento em que o teste da condição ao lado da palavra while resultar em False. Portanto, neste exemplo, a mensagem "Repetição encerrada" aparece quando o usuário digitar qualquer coisa diferente da letra "s".

Mas se você refletiu um pouco sobre o parágrafo anterior, muito provavelmente está se perguntando: "Mas pra que serve isso? Porque devo colocar o else, se simplesmente inserir o print() depois do laço teria o mesmo efeito?". E realmente, o exemplo fornecido teve como propósito demonstrar a sintaxe e o comportamento seria idêntico sem usar o else. Entretanto, a utilidade aparece em laços que contém a instrução "break" que acabamos de estudar, pois nestes casos o bloco "else" somente é executado quando a condição testada resulta em falsa, não sendo ativado quando o laço foi encerrado pelo "break". Dessa forma, temos como diferenciar estas duas situações de encerramento do laço, conforme utilizado pelo exemplo a seguir, onde a contagem final somente é exibida se o laço foi encerrado por opção do usuário, e não devido a uma entrada inválida.

print('Programa contador de repetições')
denovo = True
contador = 0
while denovo:
    contador += 1 #aumenta contador
    op = input('Digite s para repetir ou n para encerrar e ver o total de repetições:')
    if op == 'n': #n troca variável de controle que tornará condição falsa
       denovo = False
    elif op != 's': #se for s irá repetir naturalmente, senão encerra laço
       print('Erro! Opção inválida! Cancelando contagem!')
       break
else: #somente executa se laço encerrou pela condição, não pelo break
    print('O número de repetições executadas foi:', contador)
Já a outra instrução mencionada no início desta seção, a instrução "continue", não precisa nem de tradução. Em Python, ela é usada não para encerrar o laço inteiro, mas apenas aquela iteração que está ocorrendo, apenas aquela repetição, e seguir para a próxima. Analise (ou, preferencialmente, execute) o código a seguir para compreender melhor:

vogais = ['a', 'e', 'i', 'o', 'u']
while len(vogais)!=0: #enquanto lista não está vazia
    letra = vogais.pop(0) #remove o primeiro elemento
    if letra == 'i': #se for a letra 'i'
       continue #encerra essa repetição e volta para a linha do while
    print(letra, end=" ")
A saída da execução deste código é: a e o u. Isto se dá porque ao detectar a letra 'i', a interação executa a instrução "continue", que encerra aquela iteração e volta a execução para a segunda linha do código, evitando o print() que exibiria esta letra. Se no lugar do "continue" houvesse um "break", então as letras 'o' e 'u' também não teriam sido exibidas, pois o laço como um todo teria sido encerrado ao detectar a letra 'i'. Reflita sobre essa diferença, enquanto nos direcionamos à próxima estrutura comum de repetição.




3.5 Estrutura for
Condições de conclusão
No subcapítulo anterior já conseguimos combinar listas e com estruturas de repetição, mas a estrutura for, que aprenderemos agora, é ainda mais adequada para este "casamento", pois utiliza diretamente uma lista para controlar suas repetições, ao invés de uma condição lógica.

A estrutura for percorre os elementos de uma lista, armazenando cada um deles em uma variável de controle, e para cada elemento na lista em questão ela executa uma repetição do bloco de instruções dentro dela. Vale ressaltar que "for" em inglês significa "para", e a outra palavra que aparece nesta estrutura, "in", significa "em" ou "dentro". Por isso, esta estrutura de repetição, cuja sintaxe está exemplificada no código abaixo, lembra um comportamento de repetição "para cada elemento na lista".

nomes = ['Pedro','Luiza','Fer','Joe']
for n in nomes:
    print('----------------')
    print("Bom dia", n, "!")
Na segunda linha do código-exemplo anterior, observamos a sintaxe da estrutura "for". Nela, as palavras "for", "in" e o símbolo ":" (dois pontos) são sempre iguais, mas o nome da variável de controle que aparece depois da palavra "for" fica à sua escolha. Eu escolhi "n" só porque me lembra o nome da lista usada para controlar o número de repetições, que neste exemplo é chamada "nomes". Ao executar este código, as seguintes mensagens aparecem no terminal:

----------------
Bom dia Pedro !
----------------
Bom dia Luiza !
----------------
Bom dia Fer !
----------------
Bom dia Joe !
Perceba que o bloco de instruções a ser repetido pelo for (normalmente também chamadas de instruções "dentro" do for), composto por apenas duas instruções com a função print, foi repetido 4 vezes. Isso ocorreu pois esse era o número de elementos na lista indicada para controlar a repetição: a lista "nomes". E, em cada repetição, o programa estava ciente de qual era o elemento da lista sendo percorrido pois uma cópia dele sempre ficava na variável de controle, neste caso a variável "n".

Não é obrigatório usar o valor da variável de controle nas instruções repetidas pelo bloco. O exemplo a seguir demonstra esta ideia, onde uma lista é utilizada para determinar o número de repetições do for, mas os elementos desta lista não são utilizados. Quando isso ocorre, é um costume aos desenvolvedores nomear a variável de controle como "_", reforçando que ela está intencionalmente sendo ignorada.

palavras = ['teste','de','código']
for _ in palavras:
    print("Executei!")
O resultado da execução deste último exemplo é:

Executei!
Executei!
Executei!
Não é obrigatória que a criação da lista de controle utilizada pelo for seja realizada em linhas anteriores, pois a lista pode ser declarada diretamente dentro da estrutura for, como no exemplo a seguir.

for n in [2, 2, 4, 4]:
    print(n)
Além disso, caso as estruturas de repetição (tanto while quanto for) contenham apenas uma instrução a ser repetida, toda a estrutura pode ser escrita em uma única linha, ou seja, o exemplo anterior poderia ser escrito da seguinte forma:

for n in [2, 2, 4, 4]: print(n)
E assim como a estrutura while, a estrutura for também aceita uma cláusula else ao seu final, mas não me aprofundarei neste aspecto por não ser algo de uso tão comum, e principalmente porque sua lógica de funcionamento é similar àquela explicada na estrutura while-else.

Mas o que vale sim um aprofundamento é a seguinte questão: é possível utilizar a estrutura for sem declarar explicitamente uma lista?

A resposta é positiva! Pois caso não disponhamos de uma lista para controlar o número de repetições em uma estrutura for, podemos utilizar a função range(). Ao passarmos um valor inteiro como argumento a esta função, ela cria um objeto iterável que se comporta como se fosse uma lista que vai do número 0 (incluso) até o número informado (não-incluso). Por exemplo, range(6) seria interpretado pela estrutura for como se fosse a seguinte lista: [0, 1, 2, 3, 4, 5]. Similarmente, range(10) se comportaria como [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], mesmo que internamente o resultado da função não seja exatamente uma lista.

Para exemplificar a utilidade desta função na estrutura de repetição com a qual estamos trabalhando, a execução do código a seguir, que contém apenas uma linha, seria capaz de exibir no terminal a sequência de números inteiros de 0 a 1000, mesmo sem dispor de uma lista deste tamanho criada previamente.

for x in range(1001): print(x)
A função range() também pode ser útil para percorrer uma lista usando seus índices, conforme demonstração no código a seguir.

pontos = ['Norte', 'Sul', 'Leste', 'Oeste']
for i in range(len(pontos)): #inicia em 0 e vai até o comprimento da lista menos um, ou seja inicia no primeiro índice e vai até o último índice possível nessa lista
    print('No índice', i, 'está o elemento', pontos[i])
A saída do exemplo acima, ao ser executado, é:

No índice 0 está o elemento Norte
No índice 1 está o elemento Sul
No índice 2 está o elemento Leste
No índice 3 está o elemento Oeste
É obrigatório passar um número inteiro à função range() como argumento, dentro dos seus parênteses, que serve como seu limite. Porém esta função também conta com a flexibilidade de receber dois ou três argumentos. Ao receber dois números inteiros como argumentos, a função range() considera o primeiro como sendo o valor inicial desejado (incluso), e o segundo como sendo então o valor limite. Por exemplo, executar o código abaixo exibiria no terminal os valores de 3 a 8.

for num in range(3, 9): #range(início, limite)
    print(num)
Já na versão da função range() com três valores, os dois primeiros são interpretados conforme o exemplo anterior (valor inicial e valor limite), e o último torna-se o "passo", a distância entre um valor e outro nesta espécie de lista criada. Por exemplo, range(3, 9, 2) se comportaria como uma lista que inicia em 3, vai até o 9 (sem inclui-lo), mas com passos de 2, ou seja, similar à [3, 5, 7, 9]. A partir desta explicação, compreenda como o código a seguir seria capaz de exibir apenas os números ímpares entre 0 e 100 (ou seja, começando em 1 e terminando em 99, contando de 2 em 2).

for num in range(1, 100, 2): #range(início, limite, passo)
    print(num)
Vale a pena destacar que o valor de "passo" na função range() pode ser negativo! Neste caso, o valor inicial deve ser maior que o valor final, conforme exemplificado no código a seguir, que exibe uma contagem regressiva iniciando em 20 e parando em 10.

for e in range(20, 9, -1):
    print(e)
E os outros argumentos da função range(), além do passo, poderiam ser negativos? E qual é a tradução da palavra "range"? Eu não vou estar sempre aqui pra te contar, hein! Estamos quase terminando este capítulo, e depois desse só há mais um, vamos exercitar essa sua independência!




#######################################################


Agora que o funcionamento básico das estruturas de repetição for e while foram apresentados, vamos fechar o capítulo com alguns exemplos de uso um pouco mais completos.

Primeiro, imagine que você esteja codificando um jogo de adivinhação. No código, deverá ser fixado um número inteiro entre 0 e 50, e o jogador deverá tentar adivinhar que número é esse. A cada tentativa errada, o jogo dará uma dica: se o número a ser adivinhado é maior ou menor que aquele que foi digitado. O jogo se encerra apenas quando o jogador adivinhar o valor escondido. Tente realizar este exercício e depois confira abaixo um possível exemplo de solução, que certamente não é a única forma de resolver essa tarefa.

imaginado = 47 #número a adivinhar, escolha o de sua preferência
digitado = 0
print('Você entrou no jogo da adivinhação!')
print('Estou pensando em um número entre 0 e 50...')
while digitado != imaginado:
    digitado = int(input('Escreva um número inteiro com seu palpite: '))
    if digitado > imaginado:
       print('O número que pensei é MENOR! Tente novamente...')
    if digitado < imaginado:
       print('O número que pensei é MAIOR! Tente novamente...')
print('Parabéns! Você adivinhou! Fim de jogo.')
Se você gostou dessa prática, deixo como sugestão refina-la ainda mais, implementando um número máximo de tentativas incorretas. A adição desta funcionalidade poderia até mesmo fazer uso de um "break" quando o usuário acerta o número, e de um "else" quando o laço encerra por esgotamento de tentativas.

Para o próximo exemplo, imagine que você queira exibir na tela toda a tabuada de um número específico, ou seja, este número vezes 1, vezes 2, vezes 3 e assim por diante, até vezes 10. O código a seguir demonstra um exemplo de solução que escolhe exibir a tabuada do número 9, mas que pode ser facilmente ajustado ao número de sua preferência alterando a atribuição na primeira linha.

n = 9 #número do qual será exibida a tabuada
print('Vou mostrar a tabuada do', n)
for v in range(1, 11): #v irá de 1 a 10
    print(n, 'vezes', v, 'é igual a', n*v)
E se eu quisesse a tabuada de vários números, seria possível "repetir a repetição" ou seja, inserir um laço dentro de outro. Veremos mais sobre isso adiante!













