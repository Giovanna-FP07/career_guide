class Perfil:
   def __init__(self, nome, competencias):
       self.nome = nome
       self.competencias = competencias  # dicionário {"lógica": 7, "criatividade": 5}
       
   def exibir(self):
       print(f"\n--- Perfil de {self.nome} ---")
       for c, v in self.competencias.items():
           print(f"{c}: {v}/10")