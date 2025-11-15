#!/usr/bin/env python3
"""Generate sample financial crime data."""

import json
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

def generate_sample_data():
    """Generate synthetic financial crime data."""
    print("📊 Generating sample financial crime data...")
    
    # Create output directory
    sample_dir = Path("data/sample")
    sample_dir.mkdir(exist_ok=True)
    
    # Generate customers
    customers = []
    for i in range(100):
        customer = {
            'customer_id': f'CUST-{i+1:06d}',
            'name': f'Customer {i+1}',
            'risk_rating': random.choice(['LOW', 'MEDIUM', 'HIGH']),
            'account_opening_date': (datetime.now() - timedelta(days=random.randint(30, 1800))).isoformat(),
            'pep_flag': random.random() < 0.05,
            'sanctions_flag': random.random() < 0.01
        }
        customers.append(customer)
    
    # Save customers
    with open(sample_dir / "customers.json", "w") as f:
        json.dump(customers, f, indent=2)
    
    with open(sample_dir / "customers.csv", "w", newline="") as f:
        if customers:
            writer = csv.DictWriter(f, fieldnames=customers[0].keys())
            writer.writeheader()
            writer.writerows(customers)
    
    # Generate transactions
    transactions = []
    for i in range(1000):
        transaction = {
            'transaction_id': f'TXN-{i+1:08d}',
            'customer_id': random.choice(customers)['customer_id'],
            'amount': round(random.uniform(10, 50000), 2),
            'transaction_date': (datetime.now() - timedelta(days=random.randint(0, 30))).isoformat(),
            'transaction_type': random.choice(['DEBIT', 'CREDIT', 'TRANSFER']),
            'suspicious_flag': random.random() < 0.05
        }
        transactions.append(transaction)
    
    # Save transactions
    with open(sample_dir / "transactions.json", "w") as f:
        json.dump(transactions, f, indent=2)
    
    with open(sample_dir / "transactions.csv", "w", newline="") as f:
        if transactions:
            writer = csv.DictWriter(f, fieldnames=transactions[0].keys())
            writer.writeheader()
            writer.writerows(transactions)
    
    # Generate alerts
    alerts = []
    suspicious_txns = [t for t in transactions if t['suspicious_flag']]
    for i, txn in enumerate(suspicious_txns[:50]):  # Create alerts for first 50 suspicious transactions
        alert = {
            'alert_id': f'ALT-{i+1:06d}',
            'transaction_id': txn['transaction_id'],
            'customer_id': txn['customer_id'],
            'alert_type': random.choice(['LARGE_TRANSACTION', 'UNUSUAL_PATTERN', 'HIGH_RISK']),
            'severity': random.choice(['LOW', 'MEDIUM', 'HIGH']),
            'status': random.choice(['OPEN', 'INVESTIGATING', 'CLOSED']),
            'created_date': txn['transaction_date']
        }
        alerts.append(alert)
    
    # Save alerts
    with open(sample_dir / "alerts.json", "w") as f:
        json.dump(alerts, f, indent=2)
    
    print(f"✅ Generated sample data:")
    print(f"   - {len(customers)} customers")
    print(f"   - {len(transactions)} transactions")
    print(f"   - {len(alerts)} alerts")
    print(f"   - Files saved to {sample_dir}")

if __name__ == "__main__":
    generate_sample_data()
