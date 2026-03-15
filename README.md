# D&D Battlemap Controller

Un outil simple pour gérer et afficher des battlemaps et des sons pendant vos parties de Donjons & Dragons, conçu pour fonctionner sur un Raspberry Pi.

---

## Fonctionnalités

- Détection automatique des fichiers dans `maps/` et `sounds/`.
- Génération dynamique de boutons pour chaque fichier.
- Suppression des fichiers directement depuis l’interface web.
- Noms de boutons adaptés (ex: `egouts_ezdin.jpg` → “Égouts Ezdin”).
- Drag & Drop pour uploader des maps et des sons.

---

## Prérequis

- Raspberry Pi (testé sur Raspberry Pi Zero avec Raspberry Pi OS Lite).
- Python 3.x
- Un écran compatible (testé avec un écran LCD 40cm x 24.5cm).

---

## Installation

1. Clonez ce dépôt sur votre Raspberry Pi :

   ```bash
   git clone https://github.com/votre_utilisateur/dnd-battlemap-controller.git
   cd dnd-battlemap-controller
   ```

2. Installez les dépendances :

   ```bash
   pip install -r requirements.txt
   ```

3. Créez les dossiers `maps/` et `sounds/` dans le dossier `static/` et ajoutez-y vos fichiers.

4. Lancez l’application :

   ```bash
   python app.py
   ```

5. Accédez à l’interface web depuis un navigateur à l’adresse : `http://<adresse_ip_raspberry>:5000`.

---

## Utilisation

- **Afficher une map** : Cliquez sur le bouton correspondant à la map.
- **Jouer un son** : Cliquez sur le bouton correspondant au son.
- **Supprimer un fichier** : Cliquez sur le bouton ❌ à côté du fichier.
- **Uploader un fichier** : Glissez-déposez ou cliquez pour sélectionner un fichier.

---

## Contribution

Les contributions sont les bienvenues ! N’hésitez pas à ouvrir une issue ou une pull request.

---

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.
```

---

## 5. Téléchargement et déploiement sur le Raspberry Pi

### a. Cloner le dépôt
Depuis votre Raspberry Pi, clonez le dépôt dans le dossier de votre choix :

```bash
git clone https://github.com/Teazard/map-pi.git
cd map-pi
```

### b. Installer les dépendances
Installez les dépendances nécessaires :

```bash
pip install -r requirements.txt
```

### c. Lancer l’application
Lancez l’application Flask :

```bash
python app.py
```

### d. Accéder à l’interface
Ouvrez un navigateur web et accédez à l’adresse `http://<adresse_ip_raspberry>:1312`.

---
