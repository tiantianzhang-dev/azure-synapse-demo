#!/bin/bash

echo "🚀 Running Financial Crime Analysis Demo"
echo "======================================="

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "📍 Virtual environment activated"
fi

# Check if the package is installed
if ! python -c "import src.main.app" 2>/dev/null; then
    echo "⚠️  Package not properly installed. Running setup..."
    ./scripts/setup.sh
    source venv/bin/activate
fi

echo "📋 Demo Scenarios Available:"
echo "1. Suspicious Transaction Detection"
echo "2. Customer Risk Assessment"
echo "3. Regulatory Reporting"
echo "A. Run All Scenarios"
echo ""
read -p "Select scenario (1-3, A): " scenario

case $scenario in
    1)
        echo "🔍 Running Suspicious Transaction Detection..."
        python -c "
from src.main.app import FinCrimeApp
app = FinCrimeApp()
app.run_suspicious_transaction_analysis()
"
        ;;
    2)
        echo "📊 Running Customer Risk Assessment..."
        python -c "
from src.main.app import FinCrimeApp
app = FinCrimeApp()
app.run_customer_risk_assessment()
"
        ;;
    3)
        echo "📝 Running Regulatory Reporting..."
        python -c "
from src.main.app import FinCrimeApp
app = FinCrimeApp()
app.run_regulatory_reporting()
"
        ;;
    A|a)
        echo "🔄 Running All Scenarios..."
        python src/main/app.py
        ;;
    *)
        echo "❌ Invalid selection"
        exit 1
        ;;
esac

echo ""
echo "✅ Demo execution completed!"
echo "📊 Check the logs and output for results"
