# 🌐 CareerGuide AI — Orientador Inteligente de Carreiras do Futuro

**FIAP – Global Solution 2025.2**

---

## Sobre o Projeto

O **CareerGuide AI** é um sistema em **Python orientado a objetos** (OOP) que simula uma ferramenta inteligente de orientação profissional. Ele é projetado para analisar as competências técnicas e comportamentais de um usuário e recomendar as carreiras do futuro mais compatíveis.

Este projeto está totalmente alinhado ao tema **Future Skills Lab**, focado no desenvolvimento humano e nas profissões de amanhã.

---

## Objetivos do Sistema

* Criar um sistema modular usando **Programação Orientada a Objetos (OOP)**.
* Armazenar e processar dados usando estruturas nativas do Python (listas, tuplas e dicionários).
* **Calcular automaticamente a compatibilidade** entre o perfil do usuário e as carreiras.
* Gerar **recomendações personalizadas** com trilhas de aprendizado.
* Oferecer uma **interface textual simples (CLI)** para interação.


---

## Estrutura do Projeto

A estrutura do projeto segue um padrão modular com as classes de domínio separadas no diretório `models/`:

```

career_guide/
│
├── main.py             \# Ponto de entrada e interface CLI
├── README.md           \# Este arquivo
├── .gitignore          \# Arquivos e diretórios a serem ignorados
│
├── models/
│   ├── perfil.py       \# Classe Perfil
│   ├── carreira.py     \# Classe Carreira
│   └── recomendador.py \# Classe Recomendador
│
└── data/
   └── carreiras.py    \# Dados das Carreiras (Ex: Dicionários)

````

---

## Arquitetura das Classes (OOP)

A solução é baseada em três classes principais:

### 🔹 `Perfil`
Representa o usuário e suas competências avaliadas.

```python
class Perfil:
    def __init__(self, nome, competencias):
        self.nome = nome
        self.competencias = competencias
````

### 🔹 `Carreira`

Define uma carreira do futuro, suas competências essenciais e a trilha de aprendizado sugerida.

```python
class Carreira:
    def __init__(self, nome, competencias_necessarias, trilha):
        self.nome = nome
        self.competencias_necessarias = competencias_necessarias
        self.trilha = trilha
```

### 🔹 `Recomendador`

É responsável por comparar o perfil do usuário com os requisitos das carreiras, calculando a porcentagem de compatibilidade.

```python
class Recomendador:
    def comparar(self, perfil, carreira):
        # ... lógica de cálculo de score ...
        return round((score / total) * 100, 2)
```

-----

## 🖥️ Como Executar o Projeto

Certifique-se de ter o **Python 3** instalado em sua máquina.

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SEU-USUARIO/career_guide.git](https://github.com/SEU-USUARIO/career_guide.git)
    ```
2.  **Acesse o diretório:**
    ```bash
    cd career_guide
    ```
3.  **Execute o programa:**
    ```bash
    python3 main.py
    ```

-----

## Exemplo de Uso (CLI)

Ao executar, o sistema solicita a criação do perfil e, em seguida, apresenta a recomendação:

```
--- CareerGuide AI ---
1. Criar perfil
2. Sair
Escolha: 1

Seu nome: Giovanna

Avalie suas competências de 0 a 10:
lógica: 8
criatividade: 6
programação: 4
matemática: 5
comunicação: 7
empatia: 8
resolução de problemas: 7
análise crítica: 6

===== RECOMENDAÇÃO =====
Carreira ideal: UX Researcher
Compatibilidade: 77.8%

Trilha de aprendizado sugerida:
- Design Thinking
- Prototipação
- Pesquisa com usuários
```

E aqui está o exemplo visual de execução do sistema:

![Exemplo de uso do CareerGuide AI](https://github.com/user-attachments/assets/23c3c9c0-009e-4e00-acfd-531c7d39c774)

-----

## 🔗 Conexão com o Tema Future Skills Lab

O CareerGuide AI contribui diretamente para os pilares do Future Skills Lab:

  * **Mapeamento de Habilidades Essenciais:** Identifica e valoriza as competências necessárias para o futuro.
  * **Aprendizagem Contínua:** Sugere trilhas de aprendizado para o desenvolvimento profissional.
  * **Inclusão e Novas Oportunidades:** Prepara indivíduos para o trabalho do futuro, apoiado por tecnologia.

-----

## Integrantes

| Nome | RM |
| :--- | :--- |
| Giovanna Fernandes Pereira | 565434 |
| João Vitor Lima Caldeira | 566541 |

-----

## 🔒 Licença

Este é um projeto de uso acadêmico desenvolvido para a disciplina **Pensamento Computacional e Automação com Python – FIAP**.


