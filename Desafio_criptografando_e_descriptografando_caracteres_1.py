def main():
    #Designa-se valores para as variáveis letra(letra) e chave(chave).
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    letra = "d"
    chave = 7

    #Processamento.
    #Realiza o processo lógico de criptografar a variável letra.
    posicao = alfabeto.find(letra)
    novaposicao = (posicao + chave) % 26
    letracriptografada = alfabeto[novaposicao]

    #Mostra ao usuário o resultado da criptografia.
    print("A letra d criptografada é", letracriptografada)

if __name__ == '__main__':
    main()
