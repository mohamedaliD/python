etudiants = [
    {"nom" : "alice", "note" : 15, "annee" : 2},
    {"nom" : "bob", "note" : 12, "annee" : 1},
    {"nom" : "charlie", "note" : 18, "annee" : 2}
     ]

for liste in etudiants:
    for eleve in liste:
        print(eleve,liste)
