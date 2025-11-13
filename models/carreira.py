class Carreira:
   def __init__(self, nome, competencias_necessarias, trilha):
       self.nome = nome
       self.competencias_necessarias = competencias_necessarias
       self.trilha = trilha
       
   def exibir(self):
       print(f"\nCarreira: {self.nome}")
       print("Competências necessárias:")
       for c, v in self.competencias_necessarias.items():
           print(f"- {c}: {v}/10")