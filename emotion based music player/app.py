from emotion import init_detector, get_emotion
from music_player import play_music, stop_music, init_audio


def run_app():
    try:
        import cv2
        cv2_available = True
    except ImportError:
        cv2_available = False
        print('Warning: OpenCV (cv2) is not installed. Switching to manual emotion input mode.')
        print('Available emotions: happy, sad, angry, neutral')

    init_audio()

    if cv2_available:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print('Camera not working or not accessible. Switching to manual emotion input mode.')
            cv2_available = False
        else:
            detector = init_detector()

            emotion_history = []
            STABLE_FRAMES = 5
            locked_emotion = None

            while True:
                ret, frame = cap.read()
                if not ret:
                    print('Camera not working')
                    break

                detected_emotion = get_emotion(detector, frame)

                if detected_emotion:
                    cv2.putText(frame, detected_emotion, (50, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                    emotion_history.append(detected_emotion)

                    if len(emotion_history) > STABLE_FRAMES:
                        emotion_history.pop(0)

                    if len(set(emotion_history)) == 1:
                        stable_emotion = emotion_history[0]

                        if stable_emotion != locked_emotion:
                            locked_emotion = stable_emotion
                            play_music(locked_emotion)

                cv2.imshow('Emotion Music Player', frame)

                key = cv2.waitKey(1) & 0xFF

                if key == ord('q'):
                    break

                if key == ord('s'):
                    stop_music()

            cap.release()
            cv2.destroyAllWindows()

    if not cv2_available:
        print('Enter an emotion (happy, sad, angry, neutral) or q to quit:')
        while True:
            emotion = input('Emotion: ').strip().lower()
            if emotion == 'q':
                break
            elif emotion in ['happy', 'sad', 'angry', 'neutral']:
                play_music(emotion)
            else:
                print('Invalid emotion. Try again.')

    stop_music()
