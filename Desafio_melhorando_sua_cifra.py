def main():
    #Entrada de dados.
    #Solicita que o usuário inisira uma mensagem para representar a variável mensagem(mensagem).
    alfabeto = "sltvkchryimazoupjdqnbxefwg"
    mensagem = input("Por favor, insira uma mensagem para ser criptografada: ").lower()
    mensagem = "".join(m for m in mensagem if m in alfabeto)
    M_criptografada = ""

    #Solicita que o usuário insisra um número inteiro para representar a variável chave(chave).
    chave = input("Agora, insira um numero inteiro para uma chave secreta, que vai criptografar a mensagem: ")
    chave = int(chave)

    #Processamento.
    #Realiza o processo lógico de criptografar a palavra lida, na variável mensagem.
    for char in mensagem:
        if char in alfabeto:
            posicao = alfabeto.find(char)
            novaposicao = (posicao + chave) % 26
            M_criptografada = M_criptografada + alfabeto[novaposicao]
        else:
            M_criptografada = M_criptografada + char

        chave += 1

    #Mostra ao usuário o resultado da criptografia.
    print(f"Sua mensagem criptograda é:", M_criptografada)

if __name__ == '__main__':
    main()
