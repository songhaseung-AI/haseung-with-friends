def analyze_sentence(text: str) -> dict:
cleaned = text.strip()
words = cleaned.split() if cleaned else []
return {
    "length": len(cleaned),
    "word_count": len(words),
    "preview": cleaned[:80] if cleaned else "빈 문자열입니다.",
}


def main() -> None:
sample = "가천대학교 오픈소스 SW 텀프로젝트 테스트 문장입니다."
result = analyze_sentence(sample)
print(result)


if __name__ == "__main__":
main()
