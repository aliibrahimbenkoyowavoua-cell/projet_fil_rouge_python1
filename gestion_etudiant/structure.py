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