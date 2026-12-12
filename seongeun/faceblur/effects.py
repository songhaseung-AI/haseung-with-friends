import cv2


def expand_box(box, image_shape, padding=0.2):
    x, y, w, h = box
    height, width = image_shape[:2]
    pad_w, pad_h = int(w * padding), int(h * padding)
    x1, y1 = max(0, x - pad_w), max(0, y - pad_h)
    x2, y2 = min(width, x + w + pad_w), min(height, y + h + pad_h)
    return x1, y1, x2, y2


def mosaic(region, strength=12):
    # 얼굴 크기와 상관없이 가로 칸 수가 일정하도록 줄였다가 다시 키움 (strength가 클수록 칸이 커짐)
    h, w = region.shape[:2]
    blocks = max(3, 96 // max(1, strength))
    small_w = max(1, min(w, blocks))
    small_h = max(1, min(h, round(blocks * h / w)))
    small = cv2.resize(region, (small_w, small_h), interpolation=cv2.INTER_LINEAR)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)


def blur(region, strength=12):
    # 얼굴 크기에 비례하는 커널로 블러 (strength가 클수록 강함)
    h, w = region.shape[:2]
    k = max(3, min(h, w) * strength // 20)
    if k % 2 == 0:
        k += 1
    return cv2.GaussianBlur(region, (k, k), 0)


def hide_faces(image, faces, mode="mosaic", strength=12, show_box=False):
    result = image.copy()
    effect = mosaic if mode == "mosaic" else blur

    for box in faces:
        x1, y1, x2, y2 = expand_box(box, result.shape)
        result[y1:y2, x1:x2] = effect(result[y1:y2, x1:x2], strength)
        if show_box:
            cv2.rectangle(result, (x1, y1), (x2, y2), (0, 255, 0), 2)

    return result
