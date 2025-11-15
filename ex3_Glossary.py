def extraire_mots(texte):
    # Supprime ponctuation
    ponctuation = ".,;:!?\"'()[]{}-—"
    mots = []
    for mot in texte.split():
        propre = ""
        for c in mot:
            if c not in ponctuation:
                propre += c
        if propre != "":
            mots.append(propre.lower())
    return mots


def generer_glossaire(noms_fichiers):
    total_freq = {}
    
    for nom in noms_fichiers:
        try:
            with open(nom, "r", encoding="utf-8") as f:
                contenu = f.read()
        except FileNotFoundError:
            print(f"Fichier {nom} non trouvé — ignoré.")
            continue
        
        mots = extraire_mots(contenu)
        for mot in mots:
            total_freq[mot] = total_freq.get(mot, 0) + 1
    
    # Trier alphabétiquement par mot
    glossaire = sorted(total_freq.items(), key=lambda x: x[0])  # x[0] = mot
    return glossaire


def ecrire_glossaire(glossaire, sortie="glossary.txt"):
    with open(sortie, "w", encoding="utf-8") as f:
        for mot, nb in glossaire:
            f.write(f"{mot} : {nb}\n")
    print(f"Glossaire écrit dans {sortie}")



fichiers = ["texte1.txt", "texte2.txt"]
gloss = generer_glossaire(fichiers)
ecrire_glossaire(gloss)