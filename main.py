"""Best AI Shorts Formula entry writer.

Writes one compact, repeatable formula (hook lock, caption lock,
retention lock, tool chain) applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept", to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

FORMULA = (
    "0-2s alarm+phone: 'I slept; AI traded. Win?' "
    "Captions word-by-word bold low, yellow $=proof. "
    "2-10s 06:00 balance; 10-20s 02:00 buy, 03:30 sell, 05:00 stake, "
    "re-hook 'broke'; 20-30s failure, balance, 'tomorrow: repeat?' "
    "Runway 9:16, ElevenLabs 1.0, CapCut 24pt. Series: same locks"
)


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
