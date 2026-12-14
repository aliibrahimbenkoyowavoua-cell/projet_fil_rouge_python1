etudiants = []
FILIERES = ("GELO", "SRT", "DevWeb")

def ajouter_etudiant():
    matricule = f"ETU{len(etudiants)+1:03d}"
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    print("Filières :", FILIERES, "- Nombre :", len(FILIERES))
    filiere = input("Filière : ")
    if filiere not in FILIERES:
        print("Filière invalide !")
        return
    etudiant = {"matricule": matricule, "nom": nom, "prenom": prenom, "age": age, "filiere": filiere}
    etudiants.append(etudiant)
    print("Étudiant ajouté !", etudiant)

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
        print("Option pas encore faite.")