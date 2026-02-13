"""Sentiment analysis module using HuggingFace transformers.

Uses the cardiffnlp/twitter-roberta-base-sentiment model which is specifically
trained on ~58M tweets for sentiment classification (negative, neutral, positive).
"""

from dataclasses import dataclass

from transformers import AutoModelForSequenceClassification, AutoTokenizer  # type: ignore[import]


@dataclass
class SentimentResult:
    text: str
    label: str  # "negative", "neutral", "positive"
    score: float  # confidence score 0.0 - 1.0
    sentiment_value: float  # normalized: -1.0 (negative) to 1.0 (positive)


_LABEL_MAP = {
    "LABEL_0": ("negative", -1.0),
    "LABEL_1": ("neutral", 0.0),
    "LABEL_2": ("positive", 1.0),
}

MODEL_NAME = "cardiffnlp/twitter-roberta-base-sentiment-latest"


class SentimentAnalyzer:
    def __init__(self, model_name: str = MODEL_NAME) -> None:
        self._model_name = model_name
        self._tokenizer: AutoTokenizer | None = None
        self._model: AutoModelForSequenceClassification | None = None

    def load(self) -> None:
        """Load model and tokenizer. Call once at startup."""
        self._tokenizer = AutoTokenizer.from_pretrained(self._model_name)
        self._model = AutoModelForSequenceClassification.from_pretrained(self._model_name)

    def analyze(self, text: str) -> SentimentResult:
        """Analyze sentiment of a single text."""
        if self._tokenizer is None or self._model is None:
            raise RuntimeError("Model not loaded. Call load() first.")

        import torch

        inputs = self._tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
        with torch.no_grad():
            outputs = self._model(**inputs)

        scores = torch.nn.functional.softmax(outputs.logits, dim=1)[0]
        max_idx = scores.argmax().item()
        label_key = f"LABEL_{max_idx}"
        label_name, sentiment_value = _LABEL_MAP[label_key]

        return SentimentResult(
            text=text,
            label=label_name,
            score=scores[max_idx].item(),
            sentiment_value=sentiment_value,
        )

    def analyze_batch(self, texts: list[str]) -> list[SentimentResult]:
        """Analyze sentiment of multiple texts."""
        return [self.analyze(text) for text in texts]
