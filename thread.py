#Thread é uma sequência de instruções que o computador executa dentro de um programa. Permitindo que o computador realize várias tarefas simultaneamente
import threading 
#Importa a biblioteca Threading 

def par_ou_impar(num): 
    # a função verifica se um número é par ou impar
    if num % 2 == 0: 
        # Avalia se o resto da divisão da variável com 2 é igual a 0
        print(f"{num} é par.") 
        #Se True, então é  par 
    else: 
        print(f"{num} é ímpar.")
        #Senão, é impar.
def numero_primo(num): 
    #a função verifica se um número é primo
    if num <= 1:
        print(f"{num} não é um número primo.")
        return
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} não é primo.")
            return
    print(f"{num} é primo.")

def cpf_valido(cpf): 
   #a função verifica se o CPF é válido
   cpf_val = cpf.replace('.', '').replace('-', '').replace(' ', '') #replace() é responsável por eliminar strings indesejáveis
   cpf_val2 = len(cpf_val) #Conta o números de strings
   fat = 10
# Inicia o Threads. Executando a função
   soma = 0 
   if cpf_val2 == 11:
       for i in range(9):
          soma += int(cpf_val[i]) * fat #
          fat -= 1
       resto = soma % 11
       digito1 = 0
       if resto < 2:
           print(f"1º dígito verificador:{digito1}")
       else:
          digito1 = 11 - resto
          print(f"1º dígito verificador:{digito1}")
       s2 = 0
       peso = 11
       for i in range(9):
           s2 += int(cpf_val[i]) * peso
           peso -= 1
       s2 += digito1 * 2  # o 1º dígito entra com peso 2
       resto = s2 % 11
       digito2 = 0 
       if resto < 2:
           print(f"2º dígito verificador: {digito2}")
       else: 
            digito2 = 11 - resto
            print(f"2º dígito verificador:{digito2}")
       if digito1 == int(cpf_val[9]) and digito2 == int(cpf_val[10]):
            print("CPF válido")
       else:
            print("CPF inválido")
   else:
       print("CPF inválido.")

num = int(input("Digite um número = "))
cpf = input("Digite um CPF = ")

# Cria as Threads  
t1 = threading.Thread(target=par_ou_impar, args=(num,))
t2 = threading.Thread(target=numero_primo, args=(num,))
t3 = threading.Thread(target=cpf_valido, args=(cpf,))

# Inicia o Threads. Executando a função
t1.start()
t2.start()
t3.start()
# Espera a função terminar, para executar o código fora dela
t1.join()
t2.join()
t3.join()
