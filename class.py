class Aluno:
    def __init__(self,nome,turma):
        self.nome = nome
        self.turma = turma

    def apresentar(self):
        return f"Ola, sou {self.nome} da turma {self.turma}"
    
aluno1 = Aluno("Luis", "3C")
print(aluno1.apresentar())