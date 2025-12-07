def main():
    placar = 0
    #Entrada de dados.
    #Solicita que o usuário digite dois nomes, para representar a variável nomes(nomes).
    print('''Calculadora do Amor
<3 <3 <3 <3 <3 <3 <3 <3 <3 <3 <3 <3''')
    nomes = input("Digite o nome de duas pessoas: ").lower()

    #Processamento.
    #Realiza o processo lógico de acresentar pontos a variável placar, cada vez que as letras da palavra "amor" são econtradas.
    for char in nomes:
        if char in "amor":
            placar = placar + 5
            
    #Saida de dados.
    #Mostra ao usuário o placar final, a pontuação baseada nas vezes que as letras da palavra "amor" foram econtradas na variável nomes.
    print(f"Seu placar de compatibilidade é: {placar}")

    #Mostra ao usuário uma mensagem, baseada na potuação do placar final. 
    if placar < 20:
        print("Esqueça esta pessoa! Nunca vai dar certo! :(")
    if placar == 20:
        print("Vocês terão um relacionamento muito inteso! <3")
    else:
        print("Vocês são perfeitos um para o outro!!! <3 <3 <3")

if __name__ == '__main__':
    main()
