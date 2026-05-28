import random
import string

def criar_senha(tamanho=100):
    caracteres = string.ascii_letters + string.digits + "!@$*" + "1234567890"
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

