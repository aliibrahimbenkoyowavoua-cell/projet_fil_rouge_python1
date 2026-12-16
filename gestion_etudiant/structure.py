 # 12) Notes d'un étudiant

notes = {}

# a) Demander les trois notes + b) Vérifier 0 à 20
for matiere in ["Python", "Mathématiques", "Anglais"]:
    while True:
        try:
            note = float(input(f"Entrez la note de {matiere} (0 à 20) : "))
            if 0 <= note <= 20:
                break
            else:
                print("Erreur : la note doit être entre 0 et 20.")
        except ValueError:
            print("Erreur : entrez un nombre.")

    # c) Stocker dans le dictionnaire
    notes[matiere] = note

print("\nNotes enregistrées :", notes)

# d) Calculer la moyenne
moyenne = sum(notes.values()) / len(notes)
print(f"Moyenne de l'étudiant : {moyenne:.2f} / 20")