#!/usr/bin/env python3
"""
MSME AI Cash Flow Predictor - Starter Script
===========================================

Practical cash-flow forecasting tool for Indian MSMEs.
Analyzes sample invoices and payments to project liquidity
and estimate working capital needs.

Run: python cashflow_predictor.py
"""

from datetime import datetime, timedelta
from collections import defaultdict
import json

# ---------------------------------------------------------------------------
# Sample Data (typical Indian MSME invoices & payments)
# In real use, replace with CSV/JSON from accounting software or GST portal
# ---------------------------------------------------------------------------

SAMPLE_INVOICES = [
    {
        "invoice_id": "INV-2026-101",
        "customer": "Sharma Traders",
        "amount": 85000,
        "invoice_date": "2026-11-15",
        "due_date": "2026-12-15",
        "status": "outstanding",
        "gst_rate": 18
    },
    {
        "invoice_id": "INV-2026-102",
        "customer": "Patel Enterprises",
        "amount": 142000,
        "invoice_date": "2026-11-28",
        "due_date": "2026-12-28",
        "status": "outstanding",
        "gst_rate": 12
    },
    {
        "invoice_id": "INV-2026-103",
        "customer": "Kumar & Co",
        "amount": 67500,
        "invoice_date": "2026-12-02",
        "due_date": "2027-01-01",
        "status": "outstanding",
        "gst_rate": 18
    },
    {
        "invoice_id": "INV-2026-098",
        "customer": "Mehta Stores",
        "amount": 54000,
        "invoice_date": "2026-10-20",
        "due_date": "2026-11-20",
        "status": "overdue",
        "gst_rate": 5
    }
]

SAMPLE_PAYMENTS = [
    {"date": "2026-12-05", "amount": 25000, "reference": "UPI-Mehta partial"},
    {"date": "2026-12-08", "amount": 40000, "reference": "NEFT-Sharma"}
]

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def parse_date(date_str):
    """Convert YYYY-MM-DD string to datetime."""
    return datetime.strptime(date_str, "%Y-%m-%d")

def days_from_today(date_str):
    """Return number of days from today to the given date (negative = past)."""
    return (parse_date(date_str) - datetime.now()).days

# ---------------------------------------------------------------------------
# Core analysis
# ---------------------------------------------------------------------------

def analyze_cashflow(invoices, payments, forecast_days=[30, 60, 90]):
    """
    Analyze outstanding invoices and recent payments to produce
    a simple cash-flow forecast.
    """
    today = datetime.now()
    
    outstanding = [inv for inv in invoices if inv["status"] in ("outstanding", "overdue")]
    total_outstanding = sum(inv["amount"] for inv in outstanding)
    
    # Simple payment matching (by amount proximity for demo)
    recent_inflows = sum(p["amount"] for p in payments)
    
    # Project expected inflows by period based on due dates
    projections = {}
    for days in forecast_days:
        cutoff = today + timedelta(days=days)
        expected = sum(
            inv["amount"]
            for inv in outstanding
            if parse_date(inv["due_date"]) <= cutoff
        )
        projections[days] = expected
    
    # Working capital estimate (simple: 20% buffer on outstanding)
    recommended_buffer = total_outstanding * 0.20
    
    return {
        "total_outstanding": total_outstanding,
        "overdue_count": sum(1 for inv in outstanding if inv["status"] == "overdue"),
        "recent_inflows": recent_inflows,
        "projections": projections,
        "recommended_buffer": recommended_buffer,
        "outstanding_invoices": outstanding
    }

def print_report(result):
    """Pretty-print the cash-flow report."""
    print("=" * 60)
    print("  MSME CASH FLOW PREDICTOR REPORT")
    print("  Date:", datetime.now().strftime("%Y-%m-%d"))
    print("=" * 60)
    
    print(f"\nTotal Outstanding: ₹{result['total_outstanding']:,.0f}")
    print(f"Overdue Invoices: {result['overdue_count']}")
    print(f"Recent Inflows (sample): ₹{result['recent_inflows']:,.0f}")
    
    print("\n--- Expected Inflows by Period ---")
    for days, amount in result["projections"].items():
        print(f"  Next {days} days: ₹{amount:,.0f}")
    
    print(f"\nRecommended Working Capital Buffer: ₹{result['recommended_buffer']:,.0f}")
    print("(20% of outstanding as safety margin)")
    
    print("\n--- Outstanding Invoices ---")
    for inv in result["outstanding_invoices"]:
        days_left = days_from_today(inv["due_date"])
        status_note = "OVERDUE" if days_left < 0 else f"{days_left} days left"
        print(f"  {inv['invoice_id']} | {inv['customer'][:20]:<20} | ₹{inv['amount']:>8,} | {status_note}")
    
    print("\n" + "=" * 60)
    print("Note: This is a starter demo. Replace sample data with real invoices.")
    print("Extend with AI models for better payment delay prediction.")
    print("=" * 60)

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    result = analyze_cashflow(SAMPLE_INVOICES, SAMPLE_PAYMENTS)
    print_report(result)
    
    # Optional: save JSON summary
    summary = {
        "generated_on": datetime.now().isoformat(),
        "total_outstanding": result["total_outstanding"],
        "projections": result["projections"],
        "recommended_buffer": result["recommended_buffer"]
    }
    with open("cashflow_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print("\nSummary saved to cashflow_summary.json")
