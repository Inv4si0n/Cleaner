import os
import shutil

# Règles d'organisation (dictionnaire)
ORGANISATION = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".mp4": "Videos",
    ".mp3": "Musique",
    ".zip": "Archives"
}

def scan_dossier(chemin):
    """
    Scanne un dossier et retourne uniquement
    la liste des fichiers présents.
    """
    elements = os.listdir(chemin)
    fichiers = []

    for element in elements:
        chemin_complet = os.path.join(chemin, element)

        if os.path.isfile(chemin_complet):
            fichiers.append(element)

    return fichiers


def creer_dossier_si_absent(chemin):
    if not os.path.exists(chemin):
        os.makedirs(chemin)


def ranger_dossier(chemin):
    # récupération de l'inventaire
    fichiers = scan_dossier(chemin)

    # traitement des fichiers
    for fichier in fichiers:

        _, extension = os.path.splitext(fichier)
        extension = extension.lower()

        if extension in ORGANISATION:

            dossier_cible = os.path.join(
                chemin,
                ORGANISATION[extension]
            )

            creer_dossier_si_absent(dossier_cible)

            source = os.path.join(chemin, fichier)
            destination = os.path.join(dossier_cible, fichier)

            if not os.path.exists(destination):
                shutil.move(source, destination)
                print(f"{fichier} → {ORGANISATION[extension]}")
            else:
                print(f"{fichier} déjà présent, ignoré.")
        else:
            source = os.path.join(chemin, fichier)
            # ATTENTION: Destination à changer
            destination = os.path.expanduser("~\\OneDrive\\Desktop\\Divers")
            shutil.move(source, destination)


if __name__ == "__main__":
    # ATTENTION: Chemin à modifier !
    dossier_a_ranger = os.path.expanduser("~\\OneDrive\\Desktop")
    ranger_dossier(dossier_a_ranger)
