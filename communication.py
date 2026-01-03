"""
Module de communication réseau pour P1-C2
Simulation d'interception de message chiffré
"""
import socket
import threading
import time

def creer_serveur_chiffre(message_chiffre, port=12345, host='localhost'):
    """
    Crée un serveur TCP qui envoie un message chiffré.
    """
    def serveur():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind((host, port))
            s.listen()
            print(f"🔊 Serveur en écoute sur {host}:{port}")
            print(f"📨 Message à envoyer: {message_chiffre}")
            
            conn, addr = s.accept()
            with conn:
                print(f"📡 Connexion établie avec {addr}")
                # Envoyer le message chiffré
                conn.sendall(message_chiffre.encode('utf-8'))
                print(f"✅ Message chiffré envoyé à {addr}")
    
    return serveur

def intercepter_message(port=12345, host='localhost'):
    """
    Client qui intercepte le message du serveur.
    """
    print(f"\n🎯 Tentative d'interception sur {host}:{port}...")
    
    # Petit délai pour laisser le serveur se lancer
    time.sleep(1)
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            print("✅ Connecté au serveur!")
            
            # Recevoir le message
            data = s.recv(1024)
            message_intercepte = data.decode('utf-8')
            
            print(f"\n📩 MESSAGE INTERCEPTÉ:")
            print("-" * 50)
            print(message_intercepte)
            print("-" * 50)
            
            return message_intercepte
            
    except ConnectionRefusedError:
        print("❌ Impossible de se connecter au serveur!")
        return None
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return None

def simulation_complete(message_chiffre, port=12345):
    """
    Simulation complète: serveur + interception
    """
    print("\n" + "="*60)
    print("SIMULATION D'INTERCEPTION RÉSEAU (P1-C2)")
    print("="*60)
    
    # Créer et démarrer le serveur dans un thread séparé
    serveur_thread = threading.Thread(
        target=creer_serveur_chiffre(message_chiffre, port)
    )
    serveur_thread.daemon = True
    serveur_thread.start()
    
    # Laisser le temps au serveur de démarrer
    time.sleep(0.5)
    
    # Intercepter le message
    message_intercepte = intercepter_message(port)
    
    return message_intercepte