import re
import os



def is_valid_email(email):
    email = email.strip()
    if not email:
        return False
    # Regex robuste pour ce TD (supporte +, ., -, _ dans la partie locale)
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def extract_username(email):
    if "@" in email:
        return email.split("@")[0].strip()
    return ""


def extract_domain(email):
    if "@" in email:
        return email.split("@")[1].strip()
    return ""


def find_emails_in_file(path):
    emails = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            contenu = f.read()
    except FileNotFoundError:
        print(f" Fichier {path} non trouvé.")
        return emails

    # Trouver TOUTES les occurrences ressemblant à un e-mail
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    matches = re.findall(pattern, contenu)
    
    # Filtrer les valides (double vérification)
    for email in matches:
        if is_valid_email(email):
            emails.append(email)
    
    return emails



# Script principal (lecture, filtrage, génération par domaine)

def main():
    # Lire le fichier emails.txt
    input_file = "emails.txt"
    if not os.path.isfile(input_file):
        print(f" Fichier {input_file} introuvable.")
        print(" Créez un fichier 'emails.txt' dans ce dossier avec des adresses.")
        return

    emails = find_emails_in_file(input_file)
    print(f" {len(emails)} e-mails valides trouvés dans '{input_file}'.")
    if emails:
        print("Exemples :", emails[:3])

    # Regrouper par domaine
    domaines = {}
    for email in emails:
        dom = extract_domain(email)
        if dom not in domaines:
            domaines[dom] = []
        domaines[dom].append(email)

    # Générer un fichier par domaine
    if not domaines:
        print(" Aucun e-mail valide — aucun fichier généré.")
        return

    print("\n Génération des fichiers par domaine :")
    for domaine, liste in domaines.items():
        # Remplacer les '.' par '_' pour éviter les conflits (ex: gmail.com.txt)
        nom_fichier = domaine.replace(".", "_") + ".txt"
        try:
            with open(nom_fichier, "w", encoding="utf-8") as f:
                for e in liste:
                    f.write(e + "\n")
            print(f"  → {len(liste):2d} e-mails → {nom_fichier}")
        except Exception as ex:
            print(f"   Erreur écriture {nom_fichier} : {ex}")

    print("\n Terminé ! Vérifiez les fichiers générés dans ce dossier.")



if __name__ == "__main__":
    main()