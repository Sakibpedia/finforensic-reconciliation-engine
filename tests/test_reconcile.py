from finforensic_reconciliation_engine.reconcile import analyze

def test_matches_amounts():
    rows = [{"source": "ledger", "amount": 100}, {"source": "bank", "amount": 100.005}]
    result = analyze(rows)
    assert len(result["matches"]) == 1

def test_unmatched():
    rows = [{"source": "ledger", "amount": 100}, {"source": "bank", "amount": 50}]
    assert result_unmatched(rows) == [0]

def result_unmatched(rows):
    return analyze(rows)["unmatched_ledger"]
