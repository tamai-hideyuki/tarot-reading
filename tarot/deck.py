import copy
import random
from .cards import ALL_CARDS, Card


class Deck:
    def __init__(self):
        self._cards = [copy.copy(c) for c in ALL_CARDS]

    def shuffle(self) -> None:
        random.shuffle(self._cards)
        for card in self._cards:
            card.is_reversed = random.random() < 0.5

    def draw(self, n: int = 1) -> list[Card]:
        if n > len(self._cards):
            raise ValueError(f"デッキに残っているカードが{n}枚未満です")
        drawn = self._cards[:n]
        self._cards = self._cards[n:]
        return drawn

    def __len__(self) -> int:
        return len(self._cards)
