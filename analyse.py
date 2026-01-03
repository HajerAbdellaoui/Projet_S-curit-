"""
Module de cryptanalyse intelligente - P1-C1
"""
import string
from collections import Counter

def analyse_frequence(texte):
    """
    Calcule la fréquence des lettres dans un texte.
    Retourne un dictionnaire avec les fréquences.
    """
    # Convertir en minuscules et garder uniquement les lettres
    texte_min = texte.lower()
    lettres = [c for c in texte_min if c in string.ascii_lowercase]
    
    if not lettres:  # Si pas de lettres
        return {}
    
    total = len(lettres)
    # Compter les occurrences
    compteur = Counter(lettres)
    # Calculer les fréquences
    freq = {lettre: (compteur[lettre] / total) for lettre in compteur}
    
    # Trier par fréquence décroissante
    freq_triee = dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))
    return freq_triee

def dechiffrer_cesar(texte, decalage):
    """
    Déchiffre un texte chiffré par le code César.
    """
    resultat = ""
    for char in texte:
        if char.isalpha():
            # Déterminer la base (majuscule ou minuscule)
            base = ord('a') if char.islower() else ord('A')
            # Appliquer le déchiffrement César
            nouveau_char = chr((ord(char) - base - decalage) % 26 + base)
            resultat += nouveau_char
        else:
            # Garder les caractères non alphabétiques
            resultat += char
    return resultat

def evaluer_francais(texte):
    """
    Évalue si un texte ressemble à du français.
    Retourne un score basé sur la présence de mots courants.
    """
    # Liste de mots courants en français (peut être étendue)
    mots_communs = [
        "le", "la", "les", "de", "des", "un", "une", "est", "et", "dans",
        "qui", "que", "pour", "pas", "par", "avec", "sur", "son", "ses",
        "il", "elle", "nous", "vous", "ils", "elles", "je", "tu", "ce",
        "cet", "cette", "ces", "mon", "ton", "son", "notre", "votre", "leur",
        "mais", "ou", "où", "donc", "car", "si", "comme", "quand", "que"
    ]
    
    # Nettoyer le texte
    texte_propre = texte.lower()
    # Remplacer la ponctuation par des espaces
    for ponct in string.punctuation:
        texte_propre = texte_propre.replace(ponct, ' ')
    
    # Séparer en mots
    mots = texte_propre.split()
    
    if not mots:  # Si pas de mots
        return 0
    
    # Compter les mots communs
    score = 0
    for mot in mots:
        if mot in mots_communs:
            score += 1
    
    # Retourner un score normalisé
    return (score / len(mots)) * 100

def cryptanalyse_auto(texte_chiffre):
    """
    Cryptanalyse automatique d'un texte chiffré par César.
    Retourne le texte déchiffré et le décalage utilisé.
    """
    meilleur_score = -1
    meilleur_texte = ""
    meilleur_decalage = 0
    
    print("\n" + "="*50)
    print("ANALYSE CRYPTANALYTIQUE EN COURS...")
    print("="*50)
    
    # Analyse de fréquence pour orientation
    freq = analyse_frequence(texte_chiffre)
    if freq:
        print("\nFréquences des lettres (top 5):")
        for i, (lettre, pourcentage) in enumerate(list(freq.items())[:5]):
            print(f"  {lettre}: {pourcentage:.2%}")
    
    # Essayer tous les décalages possibles (0-25)
    print(f"\n{'Décalage':<10} {'Score':<10} {'Texte (extrait)'}")
    print("-" * 50)
    
    for decalage in range(26):
        texte_test = dechiffrer_cesar(texte_chiffre, decalage)
        score = evaluer_francais(texte_test)
        
        # Afficher un aperçu
        apercu = texte_test[:30] + "..." if len(texte_test) > 30 else texte_test
        print(f"{decalage:<10} {score:<10.2f} {apercu}")
        
        if score > meilleur_score:
            meilleur_score = score
            meilleur_texte = texte_test
            meilleur_decalage = decalage
    
    print("\n" + "="*50)
    print("RÉSULTAT OPTIMAL TROUVÉ !")
    print("="*50)
    
    return meilleur_texte, meilleur_decalage, meilleur_score

def afficher_resultat(texte_clair, decalage, score):
    """
    Affiche joliment le résultat de la cryptanalyse.
    """
    print(f"\n🎯 DÉCALAGE UTILISÉ : {decalage}")
    print(f"📊 SCORE DE CONFIANCE : {score:.2f}%")
    print(f"\n📝 TEXTE DÉCHIFFRÉ :")
    print("-" * 50)
    print(texte_clair)
    print("-" * 50)