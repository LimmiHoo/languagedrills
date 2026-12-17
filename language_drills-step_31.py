# === Stage 31: Взвешенный рейтинг ===
# Project: LanguageDrills
from __future__ import annotations

from dataclasses import dataclass, field
from statistics import mean

DEFAULT_WEIGHTS = {
    "frequency": 1.0,
    "recency": 0.5,
    "difficulty": 0.5,
    "consistency": 0.3,
}


@dataclass
class WordRating:
    """Рейтинг слова по взвешенной сумме нескольких показателей."""

    word_id: str
    frequency: float = 1.0
    recency: float = 1.0
    difficulty: float = 1.0
    consistency: float = 1.0
    weights: dict = field(default_factory=lambda: dict(DEFAULT_WEIGHTS))

    def weight(self, metric: str) -> float:
        """Возвращает вес для метрики, используя заданные настраиваемые веса."""
        if metric not in self.weights:
            raise ValueError(f"Unknown rating metric: {metric!r}")
        return self.weights[metric]

    def weighted_score(self) -> float:
        """Взвешенная сумма показателей, нормализованная по весам."""
        total_weight = sum(self.weights.values())
        if total_weight <= 0:
            return 0.0
        weighted_sum = 0.0
        for metric, value in self._iter_metrics():
            weighted_sum += value * self.weight(metric)
        return weighted_sum / total_weight

    def _iter_metrics(self):
        for metric in DEFAULT_WEIGHTS:
            if metric == "weights":
                continue
            yield metric, getattr(self, metric)

    def update(self, **metrics: float) -> None:
        """Обновляет значения показателей, игнорируя неизвестные метрики."""
        for metric, value in metrics.items():
            if metric in DEFAULT_WEIGHTS:
                setattr(self, metric, value)

    def merge(self, other: "WordRating") -> "WordRating":
        """Объединяет другой рейтинг, усредняя показатели по метрикам."""
        merged = WordRating(
            word_id=other.word_id,
            weights=dict(self.weights),
        )
        for metric in DEFAULT_WEIGHTS:
            if metric == "weights":
                continue
            values = [getattr(self, metric), getattr(other, metric)]
            merged._set_metric(metric, mean(values))
        return merged

    def _set_metric(self, metric: str, value: float) -> None:
        setattr(self, metric, value)
