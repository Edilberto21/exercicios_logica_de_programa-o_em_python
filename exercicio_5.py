numero_inteiro = input('Digite um número inteiro: ')
if numero_inteiro.isdigit():
  numero_inteiro = int(numero_inteiro)
  if numero_inteiro % 2 == 0:
    print(f'O número {numero_inteiro} é par')
  else:
    print(f'O número {numero_inteiro} é ímpar')