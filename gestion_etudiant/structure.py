 # 13) Partie 7 - Générer le bulletin de notes

def generer_bulletin(matricule):
    # Retrouver l'étudiant à partir du matricule
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            notes = etudiant["notes"]
            moyenne = sum(notes.values()) / len(notes)
            decision = "ADMIS" if moyenne >= 10 else "AJOURNE"

            # Affichage du bulletin
            print("=" * 50)
            print("BULLETIN DE NOTES".center(50))
            print("=" * 50)
            print(f"Matricule :  {etudiant['matricule']}")
            print(f"Nom       :  {etudiant['nom']}")
            print(f"Prénom    :  {etudiant['prenom']}")
            print("-" * 50)
            print(f"{'Matières':<30} {'Notes':>10}")
            print("-" * 50)
            for matiere, note in notes.items():
                print(f"{matiere:<30} {note:>10}")
            print("-" * 50)
            print(f"{'Moyenne générale':<30} {moyenne:>10.2f}")
            print(f"Décision : {decision}")
            print("=" * 50)
            return

    print("Matricule introuvable.")

# Test de la fonction
matricule_saisi = input("Entrez le matricule de l'étudiant : ")
generer_bulletin(matricule_saisi)