"""문장 감정 분석기 실행 파일"""
import sys

from analyzer import SentimentAnalyzer
from utils import stars_bar

SAMPLES = [
    "오늘 정말 행복하고 기분이 좋아요!",
    "서비스가 너무 별로고 다시는 안 갈 거예요.",
    "This movie was absolutely wonderful.",
]


def show(result: dict) -> None:
    print(f"문장  : {result['text']}")
    print(f"결과  : {stars_bar(result['stars'])} ({result['label']}, 신뢰도 {result['confidence']})")
    print()


def main() -> None:
    print("모델을 불러오는 중입니다 (처음에는 다운로드 때문에 오래 걸릴 수 있어요)...")
    analyzer = SentimentAnalyzer()

    if len(sys.argv) > 1:
        for text in sys.argv[1:]:
            show(analyzer.analyze(text))
        return

    print("\n[예시 문장 분석]")
    for text in SAMPLES:
        show(analyzer.analyze(text))

    print("직접 입력해 보세요. 종료하려면 q 를 입력하세요.")
    while True:
        text = input("> ").strip()
        if text.lower() == "q":
            break
        if text:
            show(analyzer.analyze(text))


if __name__ == "__main__":
    main()
