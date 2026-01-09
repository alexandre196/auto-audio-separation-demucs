# Auto-Audio-Separation-Demucs

Un script Python pour séparer automatiquement les pistes audio (voix, instruments, etc.) à partir de fichiers vidéo `.mp4` en utilisant Demucs.

Fonctionnalités
- Recherche automatiquement un fichier `.mp4` dans le dossier.
- Sépare les pistes audio en vocals, drums, bass, other.
- Export des pistes séparées au format `.wav`.
- Simple à utiliser, sans configuration complexe.
- Compatible Windows, Linux et macOS.

Installation
1. Cloner le dépôt :
git clone https://github.com/alexandre196/auto-audio-separation-demucs.git
cd auto-audio-separation-demucs

2. Créer un environnement virtuel (optionnel mais recommandé) :
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows
venv\Scripts\activate

3. Installer les dépendances :
pip install -r requirements.txt

Assurez-vous que Demucs, torch, torchaudio et moviepy sont bien installés.

Utilisation
1. Mettre un fichier `.mp4` dans le dossier du projet.
2. Lancer le script :
python Son_IA.py
3. Les pistes séparées seront générées dans un nouveau dossier `separated`.

Exemple de résultat
Après avoir lancé le script sur exemple.mp4, le dossier separated contiendra :
separated/
├─ vocals.wav   # Voix principale
├─ drums.wav    # Batterie
├─ bass.wav     # Basse
└─ other.wav    # Autres instruments

Schéma simplifié du processus
[ vidéo.mp4 ]
      │
      ▼
[ extraction audio ]  --> [ audio.wav ]
      │
      ▼
[ Demucs ]  --> séparation en 4 pistes
      │
      ▼
[ separated/ ]

Structure du projet
auto-audio-separation-demucs/
├─ Son_IA.py            # Script principal
├─ requirements.txt     # Dépendances Python
├─ README.md            # Ce fichier
├─ [vos fichiers .mp4]  # Vidéos à traiter
└─ separated/           # Résultat après traitement

Contribution
Les contributions sont les bienvenues ! Proposez des améliorations ou des corrections via des pull requests.

Licence
Ce projet est sous MIT License. Voir le fichier LICENSE pour plus de détails.
