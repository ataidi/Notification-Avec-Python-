from win10toast import ToastNotifier

# Création du gestionnaire de notification
toast = ToastNotifier()

# Affichage d'une notification simple
toast.show_toast(
    "Python",
    "Votre traitement est terminé avec succès !",
    duration=5,      # durée en secondes
    threaded=True    # évite de bloquer le programme
)

print("Notification envoyée")