nome = 'Edilberto Filho'
altura = 1.73
peso = 74
imc = peso / (altura ** 2)

# f habilita o usu de variáveis dentro da string
# as chaves {} indicam onde a variável será colocada
# pode-se usar expressões dentro das chaves {}
# Ex: {imc * 2}
# Pode-se usar formatação dentro das chaves {}
# Ex: {imc:.2f} -> 2 casas decimais
# Ex: {imc:.2%} -> porcentagem com 2 casas decimais 
# Pode-se usar quebra de linha com \n
# Ex: linha_1 = f'{nome} tem {altura} de altura\n' 
linha_1 = f'{nome} tem {altura:,.2f} de altura'
linha_2 = f'Pesa {peso} quilos e seu IMC é'
linha_3 = f'{imc:.2f}'
print(linha_1)
print(linha_2)
print(linha_3)