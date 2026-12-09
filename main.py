#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes the one-line SOL lowest-price prediction to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output).
Grounding: CoinGecko, 2026-12-09 12:24 JST - spot $59.14, 24h change
-0.29%, 24h low $58.63, 24h high $61.09, 7d low $53.21, avg 4h range ~3.5%.
"""
import os
import stat
from pathlib import Path

ENTRY = (
    "SOL 24h low: $57.48. Spot $59.14 held above $58.63 support after "
    "-0.29% drift; with 3.5% 4h ranges, expect a single probe to $57.48, "
    "not a flush to $53.21."
)


def main() -> None:
    text = ENTRY
    # Gate: UTF-8 encodable, 1-180 chars, single line.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 180, f"char count out of gate: {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert encoded.decode("utf-8") == text

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(encoded)
    # Re-read and re-verify the bytes on disk pass the same gate.
    assert out_path.read_bytes() == encoded
    os.chmod(out_path, 0o644)
    assert stat.S_IMODE(out_path.stat().st_mode) == 0o644
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
