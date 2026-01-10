Auto-Audio-Separation-Demucs
A Python script to automatically separate audio tracks (vocals, instruments, etc.) from .mp4 video files using Demucs.

Features

Automatically searches for an .mp4 file in the folder.
Separates audio tracks into vocals, drums, bass, and other.
Exports the separated tracks in .wav format.
Easy to use, no complex configuration required.
Compatible with Windows, Linux, and macOS.

Installation

Clone the repository: `git clone https://github.com/alexandre196/auto-audio-separation-demucs.git` `cd auto-audio-separation-demucs`

Create a virtual environment (optional but recommended): `python -m venv venv`

Linux/macOS: `source venv/bin/activate`

Windows: `venv\Scripts\activate`

Install the dependencies: `pip install -r requirements.txt`
Ensure that Demucs, torch, torchaudio, and moviepy are installed.

Usage

Place an .mp4 file in the project folder.

Run the script: `python Son_IA.py`
The separated tracks will be generated in a new folder named `separated`. Example result: After running the script on example.mp4, the separated folder will contain: separated/ ├─ vocals.wav # Main vocals ├─ drums.wav # Drums ├─ bass.wav # Bass └─ other.wav # Other instruments

Simplified process diagram: [video.mp4] │ ▼ [audio extraction] --> [audio.wav] │ ▼ [Demucs] --> split into 4 tracks │ ▼ [separated/]

Project structure: auto-audio-separation-demucs/ ├─ Sound_IA.py # Main script ├─ requirements.txt # Python dependencies ├─ README.md # This file ├─ [your .mp4 files] # Videos to process └─ separated/ # Result after processing

Contributions are welcome! Suggest improvements or fixes via pull requests.

License This project is licensed under the MIT License. See the LICENSE file for details.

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
