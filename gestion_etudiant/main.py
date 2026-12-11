# Dictionnaire contenant les étudiants enregistrés pendant l'exécution
etudiants = {}

recommencer = "oui"

while recommencer == "oui":

    print("\n--- Enregistrement d'un étudiant ---")

    matricule = input("Matricule : ").strip().upper()
    nom = input("Nom : ").strip()
    prenom = input("Prénom : ").strip()
    age_saisi = input("Âge : ").strip()
    filiere = input("Filière : ").strip()

    if matricule == "" or nom == "" or prenom == "" or filiere == "":
        print("Erreur : tous les champs doivent être remplis.")

    elif matricule in etudiants:
        print("Erreur : ce matricule existe déjà.")

    elif not age_saisi.isdigit():
        print("Erreur : l'âge doit être un nombre entier.")

    else:
        age = int(age_saisi)

        if age < 16:
            print("Erreur : l'étudiant doit avoir au moins 16 ans.")

        else:
            etudiants[matricule] = {
                "nom": nom,
                "prenom": prenom,
                "age": age,
                "filiere": filiere
            }

            print("\nÉtudiant enregistré avec succès.")
            print("--- Résumé de l'étudiant ---")
            print(f"Matricule : {matricule}")
            print(f"Nom       : {nom}")
            print(f"Prénom    : {prenom}")
            print(f"Âge       : {age} ans")
            print(f"Filière   : {filiere}")

    recommencer = input(
        "\nVoulez-vous enregistrer un autre étudiant ? (oui/non) : "
    ).strip().lower()

print("\nFin du programme.")