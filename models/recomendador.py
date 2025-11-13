class Recomendador:
   
   def comparar(self, perfil, carreira):
       score = 0
       total = 0

       for comp, necessario in carreira.competencias_necessarias.items():
           total += necessario
           score += min(perfil.competencias.get(comp, 0), necessario)

       return round((score / total) * 100, 2)
   
   def recomendar(self, perfil, lista_carreiras):
       melhor = None
       maior_score = 0

       for carreira in lista_carreiras:
           score = self.comparar(perfil, carreira)
           if score > maior_score:
               melhor = carreira
               maior_score = score
               
       return melhor, maior_score