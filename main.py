#!/usr/bin/env python3
from tarot.deck import Deck
from tarot.spreads import CelticCross
from tarot import display


def main() -> None:
    display.show_welcome()
    question = display.ask_question()
    display.show_shuffle_animation()

    deck = Deck()
    deck.shuffle()

    spread = CelticCross(deck)
    spread.draw()

    display.show_spread(spread, question)


if __name__ == "__main__":
    main()
