"""Alarm Clock Excuse 参赛入口：闹钟第一人称。"""
from pathlib import Path

LINE = (
    "I did ring at 7 — you negotiated like a hostage negotiator, hit snooze "
    "nine times, and I finally filed for emotional damages."
)


# 修订：人质谈判 + 情感索赔，闹钟口吻拉满。
def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
