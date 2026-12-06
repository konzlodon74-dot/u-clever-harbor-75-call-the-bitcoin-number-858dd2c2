import os

TEXT = (
    "$97,412 at 00:00 UTC on 8 December 2026 — $412M of spot BTC ETF inflows "
    "over 5 sessions and -0.028% funding force shorts to cover through "
    "$96,800 resistance, but $98,200 supply caps the +4.1% squeeze."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
