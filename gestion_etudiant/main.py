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

choix = ""

while choix != "7":
    print("========================================")
    print("GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("========================================")

    choix = input("Votre choix : ")

    if choix == "1":
        print("Ajout d'un étudiant")
    elif choix == "2":
        print("Affichage des étudiants")
    elif choix == "3":
        print("Recherche d'un étudiant")
    elif choix == "4":
        print("Enregistrement des notes")
    elif choix == "5":
        print("Affichage du bulletin")
    elif choix == "6":
        print("Affichage des statistiques")
    elif choix == "7":
        print("Programme terminé.")
    else:
        print("Choix invalide.")