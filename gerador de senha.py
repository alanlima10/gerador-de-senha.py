import random
import string

def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

def menu():
    while True:
        print("\n--- GERADOR DE SENHAS ---")
        print("1 - Gerar senha")
        print("0 - Sair")
        
        opcao = input("Escolha: ")

        if opcao == "1":
            try:
                tamanho = int(input("Tamanho da senha: "))
                print("Senha gerada:", gerar_senha(tamanho))
            except:
                print("Digite um número válido")
        elif opcao == "0":
            break
        else:
            print("Opção inválida")

menu()