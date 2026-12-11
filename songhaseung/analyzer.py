"""Hugging Face 모델로 문장 감정을 분석하는 custom 모듈"""
from transformers import pipeline

from utils import stars_to_label

MODEL_NAME = "nlptown/bert-base-multilingual-uncased-sentiment"


class SentimentAnalyzer:
    def __init__(self, model_name: str = MODEL_NAME):
        self.classifier = pipeline("sentiment-analysis", model=model_name)

    def analyze(self, text: str) -> dict:
        result = self.classifier(text)[0]
        stars = int(result["label"].split()[0])
        return {
            "text": text,
            "stars": stars,
            "label": stars_to_label(stars),
            "confidence": round(result["score"], 3),
        }
