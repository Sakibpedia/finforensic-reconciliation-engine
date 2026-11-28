"""Deterministic ledger-to-statement reconciliation."""

from __future__ import annotations

def _amount(row):
    return float(row.get("amount", row.get("Amount", 0)))

def analyze(rows, threshold=0.01):
    """Split rows by source field and greedily match equal amounts."""
    ledger, bank = [], []
    for i, row in enumerate(rows):
        target = bank if str(row.get("source", "ledger")).lower().startswith("bank") else ledger
        target.append((i, round(_amount(row), 2), row))
    used = set()
    matches = []
    for li, amount, row in ledger:
        for bi, bamount, brow in bank:
            if bi in used:
                continue
            if abs(amount - bamount) <= threshold:
                matches.append({"ledger": li, "bank": bi, "amount": amount})
                used.add(bi)
                break
    unmatched_ledger = [i for i, _, _ in ledger if i not in {m["ledger"] for m in matches}]
    unmatched_bank = [i for i, _, _ in bank if i not in used]
    return {"summary": f"{len(matches)} matched", "matches": matches,
            "unmatched_ledger": unmatched_ledger, "unmatched_bank": unmatched_bank}
