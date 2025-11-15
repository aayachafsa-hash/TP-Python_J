import json



def save_game(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f" Sauvegarde réussie dans {path}")


def load_game(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f" Fichier {path} non trouvé.")
        return None


# Jeu principal


def jeu():
    print("=" * 40)
    print(" MINI-JEU TEXTE — Sauvegarde JSON")
    print("=" * 40)

    # Chargement automatique si sauvegarde existe
    sauvegarde = load_game("save.json")
    if sauvegarde is not None:
        choix = input("Une sauvegarde existe. Charger ? (o/n) : ").strip().lower()
        if choix in ("o", "oui", "y", "yes"):
            joueur = sauvegarde
            print(" Partie chargée.")
        else:
            joueur = nouveau_joueur()
    else:
        joueur = nouveau_joueur()

    # Boucle principale
    while True:
        print("\n" + "-" * 40)
        print(f" {joueur['nom']} |  PV: {joueur['pv']}")
        inv = ", ".join(joueur["inventaire"]) if joueur["inventaire"] else "vide"
        print(f" Inventaire : {inv}")
        print("\n Actions disponibles :")
        print("1.  Attaquer")
        print("2.  Fouiller")
        print("3.  Se reposer")
        print("4.  Sauvegarder")
        print("5.  Charger")
        print("6.  Quitter")
        print("-" * 40)

        choix = input("→ Votre choix : ").strip()

        if choix == "1":
            joueur["pv"] -= 10
            print(" Vous attaquez un monstre invisible ! (PV -10)")
        elif choix == "2":
            item = "potion de vie"
            joueur["inventaire"].append(item)
            print(f" Vous trouvez une {item} !")
        elif choix == "3":
            joueur["pv"] += 20
            print(" Vous vous reposez sous un arbre. (PV +20)")
        elif choix == "4":
            save_game(joueur, "save.json")
        elif choix == "5":
            sauvegarde = load_game("save.json")
            if sauvegarde is not None:
                joueur = sauvegarde
                print(" Partie rechargée.")
        elif choix == "6":
            print(" À bientôt, aventurier !")
            break
        else:
            print(" Option invalide. Réessayez.")
        if joueur["pv"] <= 0:
            print("\n Vos PV sont à zéro. Vous vous effondrez... Game Over.")
            rejouer = input("Recommencer ? (o/n) : ").strip().lower()
            if rejouer in ("o", "oui", "y", "yes"):
                joueur = nouveau_joueur()
            else:
                print("Au revoir.")
                break


def nouveau_joueur():
    """Crée un nouveau personnage."""
    nom = input("\n Entrez votre nom d'aventurier : ").strip()
    if not nom:
        nom = "Anonyme"
    return {
        "nom": nom,
        "pv": 100,
        "inventaire": []
    }



# Lancement du jeu


if __name__ == "__main__":
    jeu()