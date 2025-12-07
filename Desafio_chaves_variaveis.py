def main():
    #Entrada de dados.
    #Solicita que o usuário inisira uma letra para representar a variável letra(letra).
    #Solicita que o usuário insisra um número inteiro para representar a variável chave(chave).
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    letra = input("Por favor, insira uma letra para criptografar: ").lower()
    chave = input("Agora, insira um numero inteiro para uma chave secreta, que vai criptografar a letra: ")
    chave = int(chave)

    #Processamento.
    #Realiza o processo lógico de criptografar a letra lida.
    posicao = alfabeto.find(letra)
    novaposicao = (posicao + chave) % 26
    letracriptografada = alfabeto[novaposicao]

    #Saida de dados.
    #Mostra ao usuário o resultado da criptografia.
    print("Sua letra criptografada é", letracriptografada)

if __name__ == '__main__':
    main()
