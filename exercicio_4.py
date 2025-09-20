nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")
if nome and idade:
  print(f'Nome: {nome}')
  print(f'Nome invertido: {nome[::-1]}')
  if ' ' in nome:
    print(f'Seu nome tem {nome.count(" ")} espaços')
  else:
    print('Seu nome não tem espaços')

  print(f'Seu nome tem {len(nome)} letras')
else: 
    print('Você deixou campos vazios')