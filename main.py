import os

TEXT = (
    "06:00 UTC + hourly scans. 1) Helius webhooks: whale transfers/slot health; "
    "Pyth+Jupiter: SOL price/liquidity cross-check; Birdeye: DEX volume/new pools; "
    "Santiment: social volume → Postgres, dedupe by signature. "
    "2) pandas 30d z-scores flag |SOL 1h|>3σ, DEX vol>2.5×median, whale netflow>$5m/h, "
    "liquidity −20%, Pyth–Jupiter gap>0.5%; P1 needs 2 independent flags. "
    "Claude summarizes flags with links. "
    "3) P1→Telegram+PagerDuty; rest→07:00 Slack digest; hash(signal,hour) mutes repeats 6h, cap 10/day. "
    "4) 429 backoff+jitter, stale>15m labelled, last-good cached, missed run=dead-man alert, log $/run."
)


def main() -> None:
    out = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
