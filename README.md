# wallet-after-payday

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![Rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/tsmile2410/wallet-after-payday/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![Reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/tsmile2410/wallet-after-payday/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

A Python 3.13 standard-library-only entry for the make.fun bounty: [**Your Wallet the Day After Payday: One Honest Line**](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22).

## Overview

Generates a single, deadpan, first-person line from your wallet the morning after payday—combining a sarcastic exclamation, real everyday bills with concrete dollar amounts, and a sharp twist ending—while enforcing strict validation (`1` line, `<= 200` UTF-8 bytes, specific dollar expense, no generic broke clichés).

### Default Output

> Bravo, Rockefeller! Rent, Wi-Fi, and that $49 2 AM "last pull" gacha charge plus a forgotten $15.99 trial left me guarding one expired gym pass and a spare house key.

*(166 characters / 166 UTF-8 bytes)*

## Architecture

- **`main.py`** — Repo-root entrypoint that prepends the script directory to `sys.path` before local imports so `python3 -P -s main.py` runs cleanly in isolated mode.
- **`thinking_module.py`** — Houses the curated `CANDIDATE_DRAFTS`, `DEFAULT_WINNING_LINE`, `generate_line()`, and `validate_line()` constraints engine.
- **`action_module.py`** — CLI and file I/O handler supporting default non-interactive output to `/output/entry.txt`, custom `--output` paths, `--interactive` review/cycling, and optional `--seed`.

## Usage

Run in default non-interactive mode (writes to `/output/entry.txt`):

```bash
python3 -P -s main.py
```

Write to a custom path for local testing:

```bash
python3 -P -s main.py --output ./entry.txt
```

Review and cycle through all 5 candidate drafts interactively:

```bash
python3 -P -s main.py --interactive --output ./entry.txt
```

## Requirements

- Python 3.13+ (standard library only, zero external dependencies).

## License

MIT — see [LICENSE](./LICENSE).
