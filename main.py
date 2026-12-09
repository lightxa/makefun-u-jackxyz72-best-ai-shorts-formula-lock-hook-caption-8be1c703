"""Best AI Shorts Formula, variant 2: FAIL-FIRST.

A mistake-first cold-open formula for 30-second faceless AI Shorts,
applied beat by beat to "I Let My AI Farm a Testnet While I Slept".
Pure stdlib, deterministic: writes one fixed text to /output/entry.txt.
"""

import os

ENTRY = (
    "FAIL-FIRST:0:00 FAILED tx;'AI broke 05:00,still won.'Loop:error paid."
    "Captions:word-by-word Anton Bold,yellow $/nums=proof,low-centre.Map:"
    "0-2 fail,6 02:00 buy,14 3:30 stake,22 error,28 $12.40,end 'same "
    "error?'Tools:Runway 9:16,11Labs 1x,CapCut,1080p30.Series:same frame,"
    "new error."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
