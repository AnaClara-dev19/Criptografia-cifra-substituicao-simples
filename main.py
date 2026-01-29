# Programa de Cifra de Substituição Simples


# Dicionário de substituição
substituicao = {
    'A': 'O', 'B': 'V', 'C': 'J', 'D': 'N', 'E': 'A', 'F': 'Z', 'G': 'W', 'H': 'R',
    'I': 'D', 'J': 'U', 'K': 'I', 'L': 'P', 'M': 'B', 'N': 'X', 'O': 'F', 'P': 'T',
    'Q': 'L', 'R': 'S', 'S': 'H', 'T': 'C', 'U': 'E', 'V': 'M', 'W': 'K', 'X': 'Q',
    'Y': 'G', 'Z': 'Y'
}


# Criar o dicionário inverso para descriptografar
# o c significa chave(A,B,C...) e v valor(O,V,J...)
inversa = {v: c for c, v in substituicao.items()}
#para cada par (c, v), cria um par (v: c)


def criptografar(texto):
    resultado = "" #string vazia é usada para acumular as letras criptografadas
    for letra in texto.upper():
        if letra in substituicao:
            resultado += substituicao[letra]
        else:
            resultado += letra
    return resultado


def descriptografar(texto):
    resultado = ""
    for letra in texto.upper():
        if letra in inversa:
            resultado += inversa[letra]
        else:
            resultado += letra
    return resultado


# Programa principal
print('Cifra de Substituição Simples')
print('1 - Criptografar')
print('2 - Sair')


opcao = input('Escolha uma opção (1 ou 2): ')


if opcao == '1':
    mensagem = input('Digite a mensagem: ')
    criptografada = criptografar(mensagem)
    print('\nMensagem criptografada:')#\n deixa uma linha em branco antes e depois da linha executada.
    print(criptografada)






    # só mostra a opção de descriptografar depois da criptografia
    print('\nDeseja descriptografar a mensagem?')
    print('1 - Sim')
    print('2 - Não')
    opcao2 = input('Escolha uma opção: ')


    if opcao2 == '1':
        descriptografada= descriptografar(criptografada)
        print('\nMensagem descriptografada:')
        print(descriptografada)

    elif opcao2 == '2':
        print('\n Programa encerrado!')
    else:
        print('Opção inválida!')


elif opcao == '2':
    print('\n Programa encerrado!')
else:
    print('\n Opção inválida!')



