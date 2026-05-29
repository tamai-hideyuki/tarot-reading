from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.rule import Rule
from rich.columns import Columns
from rich import box
from .cards import Card
from .spreads import CelticCross, Position

console = Console()

SUIT_COLORS = {
    "wands":     "bright_red",
    "cups":      "bright_cyan",
    "swords":    "bright_yellow",
    "pentacles": "bright_green",
    None:        "bright_magenta",
}

SUIT_SYMBOLS = {
    "wands":     "🔥",
    "cups":      "🌊",
    "swords":    "⚡",
    "pentacles": "🌿",
    None:        "✨",
}

ARCANA_LABEL = {
    "major": "大アルカナ",
    "minor": "小アルカナ",
}


def _card_color(card: Card) -> str:
    return SUIT_COLORS[card.suit]


def _card_symbol(card: Card) -> str:
    return SUIT_SYMBOLS[card.suit]


def _render_card_panel(pos: Position, index: int) -> Panel:
    card = pos.card
    color = _card_color(card)
    symbol = _card_symbol(card)
    orientation_color = "red" if card.is_reversed else "green"

    title = Text()
    title.append(f" {pos.number:02d}. {pos.name} ", style="bold white")

    content = Text()
    content.append(f"{symbol} ", style=color)
    content.append(card.display_name, style=f"bold {color}")
    content.append("\n")
    content.append(f"[{card.orientation}]", style=f"bold {orientation_color}")
    content.append(f"  {ARCANA_LABEL[card.arcana]}\n\n", style="dim")
    content.append("キーワード: ", style="bold dim")
    content.append("、".join(card.current_keywords), style="italic dim")
    content.append("\n\n")
    content.append(pos.description, style="dim italic")
    content.append("\n\n")
    content.append(card.current_meaning, style="white")

    return Panel(
        content,
        title=title,
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2),
    )


def _render_layout_map(positions: list[Position]) -> str:
    def card_tag(n: int) -> str:
        pos = positions[n - 1]
        card = pos.card
        rev = "↓" if card.is_reversed else " "
        short = card.name_ja[:6].ljust(6)
        return f"[{n:02d}{rev}]{short}"

    t1, t2, t3, t4, t5, t6, t7, t8, t9, t10 = (card_tag(i) for i in range(1, 11))

    lines = [
        "                ┌─────────────────┐",
        f"                │  {t5}  │  ← 意識・目標",
        "    ┌──────┐    ├─────────────────┤    ┌──────┐",
        f"    │{t3}│    │  {t1}  │    │{t7}│",
        "    │近い過去│  ┌─┤  現在の状況     ├─┐  │自分自身│",
        f"    └──────┘  │ │  {t2}  │ │  └──────┘",
        "              │ │  課題・障害     │ │  ┌──────┐",
        f"              │ └─────────────────┘ │  │{t8}│",
        "              │                     │  │外部影響│",
        "    ┌──────┐  │                     │  └──────┘",
        f"    │{t4}│  └─────────────────┘  ┌──────┐",
        f"    │潜在意識│                         │{t9}│",
        "    └──────┘                         │希望恐れ│",
        "                ┌─────────────────┐  └──────┘",
        f"                │  {t6}  │  ┌──────┐",
        f"                │  近い未来       │  │{t10}│",
        "                └─────────────────┘  │最終結果│",
        "                                     └──────┘",
    ]
    return "\n".join(lines)


def show_welcome() -> None:
    console.print()
    console.print(Rule(style="bright_magenta"))
    title = Text()
    title.append("  ✨ タロット占い ✨  ", style="bold bright_magenta")
    title.append("\n  ケルト十字スプレッド  ", style="dim")
    console.print(Panel(title, box=box.DOUBLE, border_style="magenta", padding=(1, 4)))
    console.print()


def ask_question() -> str:
    console.print("[dim]占いたいことや質問があれば入力してください。[/dim]")
    console.print("[dim]（Enterのみでスキップ）[/dim]")
    question = console.input("[bold bright_magenta]質問: [/bold bright_magenta]").strip()
    console.print()
    return question


def show_shuffle_animation() -> None:
    import time
    console.print("[dim]カードをシャッフルしています...[/dim]", end="")
    frames = ["🂠", "🂡", "🂢", "🂣", "🂠", "🂡"]
    for _ in range(2):
        for f in frames:
            console.print(f"\r[dim]カードをシャッフルしています...[/dim] " + f, end="")
            time.sleep(0.08)
    console.print("\r[green]✓ シャッフル完了                [/green]")
    console.print()


def show_spread(spread: CelticCross, question: str) -> None:
    if question:
        console.print(Panel(
            f"[bold]あなたの質問:[/bold]\n[italic bright_cyan]{question}[/italic bright_cyan]",
            border_style="cyan",
            box=box.ROUNDED,
            padding=(0, 2),
        ))
        console.print()

    console.print(Rule("[bold]カード配置[/bold]", style="dim"))
    console.print()

    layout_text = _render_layout_map(spread.positions)
    console.print(Panel(
        layout_text,
        title="[dim]ケルト十字スプレッド[/dim]",
        border_style="dim",
        box=box.SIMPLE,
    ))
    console.print()

    console.print(Rule("[bold]各カードの解釈[/bold]", style="bright_magenta"))
    console.print()

    for pos in spread.positions:
        console.print(_render_card_panel(pos, pos.number))
        console.print()

    _show_summary(spread)


def _show_summary(spread: CelticCross) -> None:
    console.print(Rule("[bold]スプレッド統計[/bold]", style="dim"))
    console.print()

    total = len(spread.positions)
    reversed_count = sum(1 for p in spread.positions if p.card.is_reversed)
    upright_count = total - reversed_count
    major_count = sum(1 for p in spread.positions if p.card.arcana == "major")

    table = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold")

    table.add_row("正位置", f"[green]{upright_count}[/green] / {total}")
    table.add_row("逆位置", f"[red]{reversed_count}[/red] / {total}")
    table.add_row("大アルカナ", f"[magenta]{major_count}[/magenta] / {total}")

    suit_counts: dict[str, int] = {}
    for pos in spread.positions:
        s = pos.card.suit or "major"
        suit_counts[s] = suit_counts.get(s, 0) + 1

    from .cards import SUIT_JA
    suit_label_map = {"major": "大アルカナ", **{k: v for k, v in SUIT_JA.items()}}
    dominant = max(suit_counts, key=suit_counts.get)
    table.add_row("最多スート", f"[bold]{suit_label_map[dominant]}[/bold] ({suit_counts[dominant]}枚)")

    console.print(Panel(table, title="[dim]リーディング統計[/dim]", border_style="dim", box=box.ROUNDED))
    console.print()

    _show_interpretation_hints(spread)

    console.print(Rule(style="dim"))
    console.print("[dim]占いの結果はあなたの内なる声と照らし合わせてください。[/dim]")
    console.print()


def _show_interpretation_hints(spread: CelticCross) -> None:
    hints = []

    reversed_count = sum(1 for p in spread.positions if p.card.is_reversed)
    if reversed_count >= 6:
        hints.append("逆位置が多く出ています。内なるエネルギーが内向きになっているか、課題が多い時期かもしれません。")
    elif reversed_count <= 2:
        hints.append("正位置が多く出ています。エネルギーが外に向かって流れやすい、前向きな時期です。")

    outcome = spread.positions[9].card
    if not outcome.is_reversed:
        hints.append(f"結果のカード「{outcome.name_ja}」は正位置。前向きな方向へ進んでいます。")
    else:
        hints.append(f"結果のカード「{outcome.name_ja}」は逆位置。何らかの修正や転換が必要かもしれません。")

    present = spread.positions[0].card
    challenge = spread.positions[1].card
    hints.append(f"現在の核心「{present.name_ja}」と課題「{challenge.name_ja}」の関係に注目してください。")

    if hints:
        hint_text = "\n\n".join(f"• {h}" for h in hints)
        console.print(Panel(
            hint_text,
            title="[bold]リーディングのヒント[/bold]",
            border_style="yellow",
            box=box.ROUNDED,
            padding=(1, 2),
        ))
        console.print()
