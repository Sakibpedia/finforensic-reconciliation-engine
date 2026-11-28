"""Desktop GUI launcher for Ledger Reconciliation Engine."""

from finforensic_core.gui import launch
from finforensic_reconciliation_engine.reconcile import analyze

if __name__ == "__main__":
    launch("Ledger Reconciliation Engine", analyze, db_path="finforensic-reconciliation-engine-cases.db")
