[![Competition Badge](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Rank Badge](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/BeastOrange/btc-close-20261207/rank.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward Badge](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/BeastOrange/btc-close-20261207/reward.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

# Bitcoin Closing Price on 7 December

Entry for the make.fun competition **Bitcoin Closing Price on 7 December** (`u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`) targeting the Binance `BTC/USDT` daily close on 7 December 2026.

## Price Call & Reasoning

- **Call:** **$45,271**
- **Reasoning:** 23.6% Fibonacci retracement of the $59,640-to-$40,833 crash (`$40,832.87 + 0.236 × ($59,639.82 − $40,832.87) = $45,271.31`), where trapped longs from the Dec 3 breakdown sell into strength.

## Binance BTC/USDT Daily Closes (UTC)

Fetched 2026-12-05 (~20:35 UTC) from `data-api.binance.vision`:

- **2026-12-02:** close `$58,934.83`
- **2026-12-03:** high `$59,639.82`, low `$50,855.00`, close `$52,853.16` (`-10.3%`)
- **2026-12-04:** low `$42,000.00`, close `$45,500.00` (`-13.9%`)
- **2026-12-05 (in progress):** open `$45,500.00`, high `$45,937.50`, low `$40,832.87`, last `~$43,235`

## How `main.py` Works

`main.py` uses Python standard library only (`os`), requires no network access, and is fully deterministic. It holds the entry text as a hardcoded constant, writes it to `/output/entry.txt` (falling back to `./output/entry.txt` if `/output` cannot be created), and prints that exact text to `stdout`.
