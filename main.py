"""
Programme principal - Projet P1 Breaking the Code
"""
import analyse
import communication

def menu_principal():
    """
    Menu principal du programme.
    """
    print("\n" + "="*60)
    print("🔐 PROJET P1 - BREAKING THE CODE")
    print("="*60)
    print("1. P1-C1: Cryptanalyse intelligente automatique")
    print("2. P1-C2: Cryptanalyse à partir de communications interceptées")
    print("3. Mode complet (P1-C1 + P1-C2)")
    print("4. Quitter")
    print("="*60)
    
    choix = input("\n👉 Votre choix (1-4): ").strip()
    return choix

def p1_c1():
    """
    Mode P1-C1: Cryptanalyse d'un texte saisi.
    """
    print("\n" + "="*60)
    print("🔍 P1-C1: CRYPTANALYSE INTELLIGENTE AUTOMATIQUE")
    print("="*60)
    
    # Option: saisie manuelle ou exemple prédéfini
    print("\nChoisissez une option:")
    print("1. Saisir un texte chiffré")
    print("2. Utiliser un exemple prédéfini")
    
    option = input("\n👉 Votre choix (1-2): ").strip()
    
    if option == "1":
        texte_chiffre = input("\n✍️  Entrez le texte chiffré: ")
    else:
        # Exemples de textes chiffrés EN FRANÇAIS
        exemples = {
        1: ("Pi wigvix iwy yr qiwweki tsvy pi gsyvw", 4),  # "Le secret est un message pour le cours"
        2: ("Yr pbqr rfg frperg", 13),  # "Le code est secret"
        3: ("Xq oapq oqemd qf oaeqq", 12)  # "Le code cesar est casse"
        }
        
        print("\nExemples disponibles:")
        for i, (texte, _) in exemples.items():
            print(f"{i}. {texte}")
        
        choix_ex = input("\n👉 Choisissez un exemple (1-3): ").strip()
        try:
            choix_ex = int(choix_ex)
            texte_chiffre, _ = exemples.get(choix_ex, exemples[1])
            print(f"\n📋 Texte exemple choisi: {texte_chiffre}")
        except:
            texte_chiffre = exemples[1][0]
            print(f"\n📋 Utilisation de l'exemple par défaut: {texte_chiffre}")
    
    # Effectuer la cryptanalyse
    texte_clair, decalage, score = analyse.cryptanalyse_auto(texte_chiffre)
    
    # Afficher le résultat
    analyse.afficher_resultat(texte_clair, decalage, score)
    
    input("\n📌 Appuyez sur Entrée pour continuer...")

def p1_c2():
    """
    Mode P1-C2: Interception réseau + cryptanalyse.
    """
    print("\n" + "="*60)
    print("🌐 P1-C2: CRYPTANALYSE À PARTIR DE COMMUNICATIONS INTERCEPTÉES")
    print("="*60)
    
    # Message chiffré à envoyer (vous pouvez le modifier)
    messages_disponibles = {
         1: ("Pi wigvix iwy yr qiwweki tsvy pi gsyvw", 4),  # "Le secret est un message pour le cours"
         2: ("Yr pbqr rfg frperg", 13),  # "Le code est secret"
         3: ("Xq oapq oqemd qf oaeqq", 12)  # "Le code cesar est casse"
    }
    
    print("\nChoisissez le message à intercepter:")
    for i, (texte, _) in messages_disponibles.items():
        print(f"{i}. {texte}")
    
    choix_msg = input("\n👉 Votre choix (1-3): ").strip()
    try:
        choix_msg = int(choix_msg)
        message_chiffre, _ = messages_disponibles.get(choix_msg, messages_disponibles[1])
    except:
        message_chiffre, _ = messages_disponibles[1]
    
    # Lancer la simulation d'interception
    message_intercepte = communication.simulation_complete(message_chiffre)
    
    if message_intercepte:
        # Analyser le message intercepté
        print("\n" + "="*60)
        print("🔍 ANALYSE DU MESSAGE INTERCEPTÉ")
        print("="*60)
        
        texte_clair, decalage, score = analyse.cryptanalyse_auto(message_intercepte)
        analyse.afficher_resultat(texte_clair, decalage, score)
    
    input("\n📌 Appuyez sur Entrée pour continuer...")

def mode_complet():
    """
    Mode complet: combine P1-C1 et P1-C2.
    """
    print("\n" + "="*60)
    print("🚀 MODE COMPLET: P1-C1 + P1-C2")
    print("="*60)
    
    # Saisie du message
    print("\n✍️  Entrez le message à chiffrer et intercepter:")
    texte_clair_original = input("Texte en clair: ")
    
    # Chiffrer avec César
    decalage = input("Décalage pour le chiffrement César (1-25, Entrée=3): ").strip()
    try:
        decalage = int(decalage) if decalage else 3
        if not 1 <= decalage <= 25:
            decalage = 3
    except:
        decalage = 3
    
    # Chiffrer le message
    texte_chiffre = ""
    for char in texte_clair_original:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            texte_chiffre += chr((ord(char) - base + decalage) % 26 + base)
        else:
            texte_chiffre += char
    
    print(f"\n🔐 Message chiffré (décalage {decalage}): {texte_chiffre}")
    
    # Intercepter et analyser
    print("\n" + "="*60)
    print("🌐 PHASE D'INTERCEPTION RÉSEAU")
    print("="*60)
    
    message_intercepte = communication.simulation_complete(texte_chiffre)
    
    if message_intercepte:
        print("\n" + "="*60)
        print("🔍 PHASE DE CRYPTANALYSE")
        print("="*60)
        
        texte_clair, decalage_trouve, score = analyse.cryptanalyse_auto(message_intercepte)
        analyse.afficher_resultat(texte_clair, decalage_trouve, score)
        
        # Vérification
        if texte_clair.lower() == texte_clair_original.lower():
            print("\n✅ SUCCÈS: Le message original a été retrouvé!")
        else:
            print("\n⚠️  Attention: Le message déchiffré diffère de l'original.")
    
    input("\n📌 Appuyez sur Entrée pour continuer...")

def main():
    """
    Fonction principale.
    """
    print("Bienvenue dans le projet 'Breaking the Code'!")
    print("Développé avec Thonny pour le cours de Sécurité Informatique")
    
    while True:
        choix = menu_principal()
        
        if choix == "1":
            p1_c1()
        elif choix == "2":
            p1_c2()
        elif choix == "3":
            mode_complet()
        elif choix == "4":
            print("\n👋 Au revoir! Merci d'avoir utilisé le programme.")
            break
        else:
            print("\n❌ Choix invalide. Veuillez réessayer.")
            input("Appuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    main()