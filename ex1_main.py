from textutils import clean_text, count_words, most_common_words, save_report

try:
    with open("input.txt", "r", encoding="utf-8") as f:
        contenu = f.read()
except FileNotFoundError:
    print(" Erreur : fichier 'input.txt' introuvable.")
    exit(1)


save_report("report.txt", contenu)

print(" Rapport généré dans 'report.txt'")