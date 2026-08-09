frase = 'matheus felipe faria santos'

#Pega só o primeiro nome
primeiro_nome = frase.split()[0]

#conta as letras
qtd_letras = len(primeiro_nome)

#Mostra o resultado
print(f'O primeiro nome é {primeiro_nome} e tem {qtd_letras} letras')


#Digite o número que quiser aqui
numero = 4827

#Pegando cada parte
unidade = numero % 10
dezena = (numero // 10) % 10
centena = (numero // 100) % 10
milhar = (numero // 1000) % 10

#Mostrando o resultado
print(f'Número:{numero}')
print(f'Unidade:{unidade}')
print(f'Dezena:{dezena}')
print(f'Centena:{centena}')
print(f'Unidade de milhar:{milhar}')