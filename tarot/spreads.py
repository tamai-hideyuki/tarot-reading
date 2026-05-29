from dataclasses import dataclass
from .cards import Card
from .deck import Deck


@dataclass
class Position:
    number: int
    name: str
    description: str
    card: Card = None


CELTIC_CROSS_POSITIONS = [
    Position(1,  "現在の状況",     "あなたを取り巻く中心的な状況やエネルギー"),
    Position(2,  "課題・障害",     "あなたの行く手を遮るもの、または助けになるもの"),
    Position(3,  "意識・目標",     "意識上にある目標、または理想とする状況"),
    Position(4,  "潜在意識",       "意識していない深層の感情や影響"),
    Position(5,  "近い過去",       "最近起きた出来事で現在に影響しているもの"),
    Position(6,  "近い未来",       "近い将来に訪れる可能性が高い出来事"),
    Position(7,  "あなた自身",     "現在のあなたの姿、態度、感情"),
    Position(8,  "外部の影響",     "周囲の環境や他者があなたに与える影響"),
    Position(9,  "希望と恐れ",     "あなたが秘かに望んでいること、または恐れていること"),
    Position(10, "最終的な結果",   "この状況が向かう最終的な結果・結末"),
]


class CelticCross:
    def __init__(self, deck: Deck):
        self.deck = deck
        self.positions: list[Position] = [
            Position(p.number, p.name, p.description) for p in CELTIC_CROSS_POSITIONS
        ]

    def draw(self) -> None:
        cards = self.deck.draw(10)
        for pos, card in zip(self.positions, cards):
            pos.card = card
