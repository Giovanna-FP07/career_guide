from models.carreira import Carreira

carreiras = [
   Carreira(
       "Cientista de Dados",
       {
           "lógica": 8,
           "matemática": 8,
           "programação": 7,
           "comunicação": 5
       },
       ["Python", "Estatística", "Machine Learning"]
   ),

   Carreira(
       "Engenheiro de IA",
       {
           "lógica": 9,
           "programação": 9,
           "criatividade": 6,
           "resolução de problemas": 8
       },
       ["Redes Neurais", "Deep Learning", "GitHub"]
   ),
   
   Carreira(
       "UX Researcher",
       {
           "criatividade": 8,
           "comunicação": 8,
           "empatia": 9,
           "análise crítica": 7
       },
       ["Design Thinking", "Prototipação", "Pesquisa com usuários"]
   )
]