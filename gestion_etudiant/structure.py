etudiants = []

def ajouter_etudiant():
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    note = input("Note /20 : ")
    etudiants.append({"nom": nom, "prenom": prenom, "note": note})
    print("Étudiant ajouté !")

while True:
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
        ajouter_etudiant()
    elif choix == "7":
        print("Au revoir !")
        break
    else:
        print("Option pas encore faite, on la fera après.")

        def ajouter_etudiant():
    matricule = f"ETU{len(etudiants)+1:03d}"
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")

    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
    etudiants.append(etudiant)
    print("Étudiant ajouté !", etudiant)