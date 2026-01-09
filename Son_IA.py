"""
Script "Auto-Detect" pour séparer les pistes audio.
cherche automatiquement un .mp4 dans le dossier.
"""

import os
import sys
import warnings
import argparse
from pathlib import Path

try:
    import torch
    import torchaudio
    import soundfile as sf
    from moviepy.editor import VideoFileClip
    from demucs.pretrained import get_model
    from demucs.apply import apply_model
except ImportError as e:
    print(f"❌ Il manque une bibliothèque : {e}")
    sys.exit(1)

warnings.filterwarnings("ignore")

# =========================
# CONFIGURATION
# =========================
MODEL_NAME = "htdemucs"
SAMPLE_RATE = 44100

# =========================
# FONCTIONS
# =========================

def check_device():
    if torch.cuda.is_available():
        print("🚀 GPU NVIDIA détecté (CUDA).")
        return "cuda"
    else:
        print("⚠️ Aucun GPU. Utilisation du CPU.")
        return "cpu"

def extract_audio(video_path: Path, output_wav: Path):
    print(f"🎬 Extraction de l'audio : {video_path.name}")
    try:
        clip = VideoFileClip(str(video_path))
        output_wav.parent.mkdir(parents=True, exist_ok=True)
        
        clip.audio.write_audiofile(
            str(output_wav), 
            fps=SAMPLE_RATE, 
            codec='pcm_s16le', 
            logger=None, 
            verbose=False
        )
        clip.close()
        print(f"✅ Audio extrait : {output_wav}")
    except Exception as e:
        print(f"❌ Erreur extraction : {e}")
        sys.exit(1)

def separate_sources(audio_path: Path, output_dir: Path, device: str):
    print(f"🧠 Chargement du modèle '{MODEL_NAME}'...")
    
    try:
        model = get_model(MODEL_NAME)
        model.to(device)
        model.eval()
        
        print(f"🔊 Chargement du fichier WAV...")
        waveform, sr = torchaudio.load(str(audio_path))
        
        if sr != SAMPLE_RATE:
            resampler = torchaudio.transforms.Resample(sr, SAMPLE_RATE)
            waveform = resampler(waveform)
        
        if waveform.ndim == 1:
            waveform = waveform.unsqueeze(0).unsqueeze(0)
        elif waveform.ndim == 2:
            waveform = waveform.unsqueeze(0)
            
        waveform = waveform.to(device)
        
        print(f"🔊 Séparation en cours...")
        with torch.no_grad():
            sources = apply_model(
                model, waveform, device=device, 
                split=True, shifts=1, progress=True
            )
        
        print("💾 Sauvegarde des pistes...")
        output_dir.mkdir(parents=True, exist_ok=True)
        
        sources_list = model.sources
        sources = sources[0]
        
        for i, source_name in enumerate(sources_list):
            source_tensor = sources[i].cpu()
            audio_numpy = source_tensor.numpy().T
            out_path = output_dir / f"{source_name}.wav"
            sf.write(str(out_path), audio_numpy, SAMPLE_RATE)
            print(f"   ✅ Écrit : {source_name}.wav")
            
    except Exception as e:
        print(f"❌ Erreur lors de la séparation : {e}")
        sys.exit(1)

# =========================
# MAIN
# =========================

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    # nargs='?' rend l'argument optionnel
    parser.add_argument("video", nargs='?', default=None, help="Chemin de la vidéo (optionnel)")
    parser.add_argument("--output", "-o", default="separated_output", help="Dossier de sortie")
    args = parser.parse_args()
    
    # LOGIQUE AUTOMATIQUE : Si pas de vidéo donnée, on cherche dans le dossier actuel
    video_path = None
    
    if args.video:
        video_path = Path(args.video)
    else:
        print("⚠️ Aucun fichier spécifié. Recherche automatique d'une vidéo (.mp4 ou .mkv)...")
        # Cherche tous les mp4 et mkv dans le dossier courant
        found_videos = list(Path(".").glob("*.mp4")) + list(Path(".").glob("*.mkv"))
        
        if found_videos:
            # On prend le premier fichier trouvé
            video_path = found_videos[0]
            print(f"👉 Vidéo trouvée automatiquement : {video_path.name}")
        else:
            print("❌ Aucune vidéo .mp4 ou .mkv trouvée dans ce dossier !")
            print("💡 Astuce : Place ta vidéo dans le dossier C:\\Users\\alexa\\Desktop\\SON_IA\\")
            sys.exit(1)

    if not video_path.exists():
        print(f"❌ Fichier introuvable : {video_path}")
        sys.exit(1)
        
    video_name = video_path.stem
    output_base = Path(args.output)
    session_dir = output_base / video_name
    wav_path = session_dir / "extracted_audio.wav"
    
    try:
        device = check_device()
        extract_audio(video_path, wav_path)
        separate_sources(wav_path, session_dir, device)
        
        print("\n" + "="*40)
        print(f"🎉 TERMINÉ ! Résultats dans : {session_dir}")
        print("="*40)
        
    except KeyboardInterrupt:
        print("\n⚠️ Arrêté par l'utilisateur.")