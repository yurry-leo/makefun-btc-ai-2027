"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""

LINE = (
    "My 70% bet for Dec 31, 2027: over 90% of AI-agent payments settle "
    "in stablecoins and under 5% over Lightning - agents need stable "
    "prices, so Bitcoin is collateral, not cash."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
