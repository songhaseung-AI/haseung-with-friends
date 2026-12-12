import cv2

CASCADE_FILE = "haarcascade_frontalface_default.xml"
DETECT_MAX_SIDE = 1280


def load_detector():
    path = cv2.data.haarcascades + CASCADE_FILE
    detector = cv2.CascadeClassifier(path)
    if detector.empty():
        raise RuntimeError(
            "얼굴 검출 모델을 불러오지 못했어요. opencv-python 4.x가 설치되어 있는지 확인하세요."
        )
    return detector


def detect_faces(image, detector=None, scale_factor=1.1, min_neighbors=5):
    if detector is None:
        detector = load_detector()

    # 큰 사진은 줄여서 검출한 뒤 좌표를 원래 크기로 되돌림
    height, width = image.shape[:2]
    ratio = min(1.0, DETECT_MAX_SIDE / max(height, width))
    small = cv2.resize(image, None, fx=ratio, fy=ratio) if ratio < 1.0 else image

    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    min_side = max(24, min(gray.shape[:2]) // 25)

    faces = detector.detectMultiScale(
        gray,
        scaleFactor=scale_factor,
        minNeighbors=min_neighbors,
        minSize=(min_side, min_side),
    )

    return [tuple(int(v / ratio) for v in face) for face in faces]
