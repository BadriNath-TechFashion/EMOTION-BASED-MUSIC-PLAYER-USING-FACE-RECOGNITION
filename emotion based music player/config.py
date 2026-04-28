import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(BASE_DIR)

music_dir = os.path.join(BASE_DIR, 'music')
if not os.path.isdir(music_dir):
    music_dir = os.path.join(PARENT_DIR, 'music')

emotion_music = {
    'happy': os.path.join(music_dir, 'happy.mp3'),
    'sad': os.path.join(music_dir, 'sad.mp3'),
    'angry': os.path.join(music_dir, 'angry.mp3'),
    'neutral': os.path.join(music_dir, 'neutral.mp3')
}

emotion_links = {
    'happy': 'https://www.youtube.com/results?search_query=happy+songs',
    'sad': 'https://www.youtube.com/results?search_query=sad+songs',
    'angry': 'https://www.youtube.com/results?search_query=workout+songs',
    'neutral': 'https://www.youtube.com/results?search_query=chill+music'
}
