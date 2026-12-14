etudiants = []
FILIERES = ("GELO", "SRT", "DevWeb")

def ajouter_etudiant():
    n = int(input("Combien d'étudiants ? "))
    for i in range(n):
        matricule = f"ETU{len(etudiants)+1:03d}"
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        age = int(input("Âge : "))
        print("Filières :", FILIERES, "- Nombre :", len(FILIERES))
        filiere = input("Filière : ")
        if filiere not in FILIERES:
            print("Filière invalide !")
            continue
        etudiants.append({"matricule": matricule, "nom": nom, "prenom": prenom, "age": age, "filiere": filiere})
        print("Ajouté !", matricule)

def afficher_etudiants():
    print("Total :", len(etudiants))
    for e in etudiants:
        print(e)

def rechercher_etudiant():
    m = input("Matricule à chercher (ex: ETU001) : ")
    for e in etudiants:
        if e["matricule"] == m:
            print("Trouvé :", e)
            return
    print("Pas trouvé, il n'appartient pas à la liste.")
    indice = int(input("Ou tape l'indice dans la liste (0,1,2...) : "))
    if 0 <= indice < len(etudiants):
        print(etudiants[indice])
    else:
        print("Indice invalide.")

def trier_etudiants():
    etudiants.sort(key=lambda e: e["nom"])
    print("Trié par nom !")
    afficher_etudiants()

while True:
    print("========================================")
    print("GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques / Trier")
    print("7. Quitter")
    print("========================================")
    choix = input("Votre choix : ")
    if choix == "1":
        ajouter_etudiant()
    elif choix == "2":
        afficher_etudiants()
    elif choix == "3":
        rechercher_etudiant()
    elif choix == "6":
        trier_etudiants()
    elif choix == "7":
        print("Au revoir !")
        break
    else:
        print("Option pas encore faite.")