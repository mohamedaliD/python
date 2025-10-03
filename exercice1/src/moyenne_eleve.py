etudiants = [
    {"nom" : "alice", "note" : 15, "anee" : 2},
    {"nom" : "bob", "note" : 12, "anee" : 2},
    {"nom" : "charlie", "note" : 18, "anee" : 1},
    {"nom" : "tata", "note" : 8, "anee" : 1}

]



def filter_note(list_etudiants):
    for etudiant in list_etudiants:
        if etudiant["note"]>=12:
            print(etudiant["nom"])


def calcul_moyenne(list_etudiants):
        years = set(element["annee"] for element in list_etudiants)
        
        for year in years:
            notes=[]
            for eleve in list_etudiants:
                if eleve["annee"]==year:
                    notes.append(eleve["note"])
            moy = sum(notes)/len(notes)
            print("la moyenne de l annee " + str(year) + " ="  + str(moy)) 


calcul_moyenne(etudiants)



def creer(list_etudiants):
    resultat = []
    for etudiant in list_etudiants:
        note = etudiant["note"]
        mention =""
        if note>=17: 
            mention = "tres bien"
        elif (13<etudiant["note"]<17):
            mention = " bien"
        elif 10<etudiant["note"]<13:
            mention = "passable"
        else :
            mention = "insuffisant"
        resultat.append({
            "nom" : etudiant["nom"],
            "mention" : mention
        })
    return resultat


filter_note(etudiants)
