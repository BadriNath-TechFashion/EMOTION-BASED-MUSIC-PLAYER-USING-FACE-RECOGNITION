import os
import subprocess
from config import emotion_music, emotion_links

try:
    import pygame
    _PYGAME_AVAILABLE = True
except ImportError:
    pygame = None
    _PYGAME_AVAILABLE = False

# 🔥 Track last played emotion
last_emotion_played = None


def init_audio():
    global _PYGAME_AVAILABLE
    if _PYGAME_AVAILABLE:
        try:
            pygame.mixer.init()
        except Exception:
            _PYGAME_AVAILABLE = False


def _open_local_audio(filepath):
    if os.name == 'nt':
        os.startfile(filepath)
    elif os.name == 'posix':
        opener = 'open' if os.uname().sysname == 'Darwin' else 'xdg-open'
        subprocess.Popen([opener, filepath])
    else:
        subprocess.Popen([filepath], shell=True)


def play_music(emotion):
    global last_emotion_played

    try:
        # 🚫 Prevent multiple YouTube tabs
        if emotion == last_emotion_played:
            return

        last_emotion_played = emotion

        print("Playing:", emotion)

        local_file = emotion_music.get(emotion)

        # 🔥 Open YouTube ONLY ONCE
        if emotion in emotion_links:
            if os.name == 'nt':
                os.system(f"start {emotion_links[emotion]}")
            else:
                subprocess.Popen(["xdg-open", emotion_links[emotion]])

        # 🔥 Play local file
        if local_file and os.path.exists(local_file):
            if _PYGAME_AVAILABLE:
                pygame.mixer.music.stop()
                pygame.mixer.music.load(local_file)
                pygame.mixer.music.play(-1)
            else:
                _open_local_audio(local_file)

    except Exception as e:
        print("Music error:", e)


def stop_music():
    global last_emotion_played

    # 🔁 Reset so next emotion can trigger again
    last_emotion_played = None

    if _PYGAME_AVAILABLE:
        pygame.mixer.music.stop()

    print("Music Stopped")