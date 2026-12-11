"""별점 변환과 출력 형식을 담당하는 custom 모듈"""


def stars_to_label(stars: int) -> str:
    """1~5점 별점을 한글 감정 라벨로 변환"""
    if stars <= 2:
        return "부정"
    if stars == 3:
        return "중립"
    return "긍정"


def stars_bar(stars: int) -> str:
    """별점을 별 모양 문자열로 표시 (예: ★★★★☆)"""
    return "★" * stars + "☆" * (5 - stars)
