from Criador_de_Senhas import criar_senha

print(f"Bem vindo Ao gerenciador de senhas")
op1 = int(input("1 - Criar a senha."))
op2 = int(input("2 - Adicionar senha."))
op3 = int(input("3 - Excluir senha."))

if op1 == 1:
   senha = criar_senha
print(senha)