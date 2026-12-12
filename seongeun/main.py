import argparse
import os
import sys

import cv2

from faceblur import detect_faces, hide_faces, load_detector


def parse_args():
    parser = argparse.ArgumentParser(description="사진 속 얼굴을 자동으로 찾아 모자이크/블러 처리합니다.")
    parser.add_argument("image", nargs="?", help="처리할 사진 경로")
    parser.add_argument("-o", "--output", default="result.jpg", help="저장할 파일 이름 (기본: result.jpg)")
    parser.add_argument("-m", "--mode", choices=["mosaic", "blur"], default="mosaic", help="가리는 방식 (기본: mosaic)")
    parser.add_argument("-s", "--strength", type=int, default=12, help="가리는 강도, 클수록 강함 (기본: 12)")
    parser.add_argument("--box", action="store_true", help="찾은 얼굴에 초록색 박스 표시")
    parser.add_argument("--webcam", action="store_true", help="웹캠으로 실시간 모자이크 (q: 종료, s: 저장)")
    return parser.parse_args()


def save(path, image):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    if not cv2.imwrite(path, image):
        sys.exit(f"저장에 실패했어요: {path}")
    print(f"저장 완료: {os.path.abspath(path)}")


def run_image(args, detector):
    image = cv2.imread(args.image)
    if image is None:
        sys.exit(f"사진을 열 수 없어요: {args.image}")

    faces = detect_faces(image, detector)
    result = hide_faces(image, faces, args.mode, args.strength, args.box)

    print(f"찾은 얼굴: {len(faces)}개")
    save(args.output, result)


def run_webcam(args, detector):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        sys.exit("웹캠을 열 수 없어요. 카메라 권한을 확인하세요.")

    print("q: 종료 / s: 현재 화면 저장")
    fails = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            # 카메라가 켜지는 동안 첫 몇 프레임은 비어 있을 수 있음
            fails += 1
            if fails > 30:
                break
            continue
        fails = 0

        faces = detect_faces(frame, detector)
        result = hide_faces(frame, faces, args.mode, args.strength, args.box)
        cv2.imshow("Face Mosaic", result)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("s"):
            save(args.output, result)

    cap.release()
    cv2.destroyAllWindows()


def main():
    args = parse_args()
    detector = load_detector()

    if args.webcam:
        run_webcam(args, detector)
    elif args.image:
        run_image(args, detector)
    else:
        sys.exit("사용법: python3 main.py 사진.jpg  (또는 python3 main.py --webcam)")


if __name__ == "__main__":
    main()
