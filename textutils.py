import string

def clean_text(text:str) -> str:
    cleaned = ''.join(char.lower() for char in text if char not in string.punctuation)
    cleaned_f = [word.strip() for word in cleaned.split()]
    return ' '.join(cleaned_f)

def count_words(text:str) -> int:
    return len(text.split())

def most_common_words(text:str, top=5) -> list[str]:
    freq = {}
    mots = clean_text(text)
    for mot in mots.split():
        if mot in freq:
            freq[mot] += 1
        else:
            freq[mot] = 1
    l = list(freq.items())
    l.sort(key=lambda x:x[1], reverse = True)
    return [x[0] for x in l][:top]
    

def save_report(filename:str, content:str):
    with open(filename, 'w') as file:
        file.write(f"Le nombre de mots : {count_words(content)}\n")
        file.write(f"Les top 5 mots : {most_common_words(content)}\n")
        file.write(f"Le texte nettoye : {clean_text(content)}\n")