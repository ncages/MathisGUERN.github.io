
import tkinter as tk
from tkinter import messagebox

# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("StudyBoost")
fenetre.geometry("400x300")

score = 0

# Questions
questions = [
    {
        "question": "Quelle est la capitale de la France ?",
        "reponses": ["Paris", "Londres", "Berlin", "Madrid"],
        "bonne": "Paris"
    },
    {
        "question": "Combien font 2 + 2 ?",
        "reponses": ["3", "4", "5", "6"],
        "bonne": "4"
    }
]

index_question = 0

def verifier(reponse):
    global score, index_question

    if reponse == questions[index_question]["bonne"]:
        score += 1

    index_question += 1

    if index_question < len(questions):
        afficher_question()
    else:
        messagebox.showinfo(
            "Résultat",
            f"Ton score est {score}/{len(questions)}"
        )
        fenetre.quit()

def afficher_question():
    question_label.config(
        text=questions[index_question]["question"]
    )

    for i in range(4):
        boutons[i].config(
            text=questions[index_question]["reponses"][i],
            command=lambda rep=questions[index_question]["reponses"][i]: verifier(rep)
        )

# Titre
titre = tk.Label(
    fenetre,
    text="StudyBoost",
    font=("Arial", 20)
)
titre.pack(pady=10)

# Question
question_label = tk.Label(
    fenetre,
    text="",
    font=("Arial", 14)
)
question_label.pack(pady=20)

# Boutons réponses
boutons = []

for i in range(4):
    bouton = tk.Button(
        fenetre,
        text="",
        width=20,
        height=2
    )
    bouton.pack(pady=5)
    boutons.append(bouton)

afficher_question()

fenetre.mainloop()