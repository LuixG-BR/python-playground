nome = "Luis"
idade = 17
altura = 1.76
estudante = True

# lista (Mutavel)
notas = [8,7,9]
notas.append(10)

# Tupla (Imutavel)
coordenada = (10,20)

# Dicionario (chave e valor)
aluno = {
    "nome": "Luis",
    "turma": "3C"
}

# Conjunto (elementos unicos)
numeros = {1,1,1,1,2,2,2,2,3,3,3,3,3,3}
print(numeros)

# Type hints (opcional)
nome2: str = "LUIS"
idade2: int = 17
altura2: float = 1.76
estudante2: bool = True

def somar(a: int, b: int) -> int: 
    return a + b

MAX_TENTATIVAS = 3 # Constatnte 


