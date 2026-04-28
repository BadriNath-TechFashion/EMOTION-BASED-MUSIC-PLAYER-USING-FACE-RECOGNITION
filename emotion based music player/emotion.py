def init_detector():
    try:
        from fer.fer import FER
    except ImportError:
        print('Warning: FER is not installed. Face emotion detection will not run.')
        return None
    except Exception as e:
        print('Detector import error:', e)
        return None

    try:
        return FER()
    except Exception as e:
        print('Detector init error:', e)
        return None

def get_emotion(detector, frame):
    if detector is None:
        return None

    try:
        # FER expects RGB images; OpenCV provides BGR.
        frame_rgb = frame[:, :, ::-1]
        result = detector.detect_emotions(frame_rgb)

        if result:
            emotions = result[0].get('emotions', {})
            if emotions:
                return max(emotions, key=emotions.get)
    except Exception as e:
        print('Emotion detection error:', e)
        return None

    return None
