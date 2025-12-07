def main():
    #Designa-se valores para as variáveis palavra(palavra) e chave(chave).
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    palavra = "omqemd"
    chave = 12
    palavradescriptografada = ""

    #Processamento.
    #Realiza o processo lógico de descriptografar a variável palavra.
    for palavra in palavra.lower():
        if palavra in alfabeto:
            posicao = alfabeto.find(palavra)
            novaposicao = (posicao - chave) % 26
            palavradescriptografada += alfabeto[novaposicao]
        else:
            palavradescriptografada += letra

    #Mostra ao usuário o resultado da descriptografia.
    print("A palavra omqemd, descriptografada é", palavradescriptografada)

if __name__ == '__main__':
    main()
