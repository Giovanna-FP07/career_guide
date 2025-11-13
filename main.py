from models.perfil import Perfil
from models.recomendador import Recomendador
from data.carreiras import carreiras

def cadastrar_perfil():
   nome = input("Seu nome: ")

   print("\nAvalie suas competências de 0 a 10:")
   competencias = {}

   lista = ["lógica", "criatividade", "programação", "matemática",
            "comunicação", "empatia", "resolução de problemas",
            "análise crítica"]
   
   for comp in lista:
       valor = int(input(f"{comp}: "))
       competencias[comp] = valor

   return Perfil(nome, competencias)


def menu():
   while True:
       print("\n--- CareerGuide AI ---")
       print("1. Criar perfil")
       print("2. Sair")

       opcao = input("Escolha: ")

       if opcao == "1":
           perfil = cadastrar_perfil()
           rec = Recomendador()

           melhor, score = rec.recomendar(perfil, carreiras)

           print("\n===== RECOMENDAÇÃO =====")
           print(f"Carreira ideal: {melhor.nome}")
           print(f"Compatibilidade: {score}%")
           print("\nTrilha de aprendizado sugerida:")
           for item in melhor.trilha:
               print(f"- {item}")

       elif opcao == "2":
           print("Saindo...")
           break
       
       else:
           print("Opção inválida!")
           
menu()