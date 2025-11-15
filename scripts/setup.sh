#!/bin/bash

echo "🔧 Setting up Financial Crime Analysis Demo"
echo "=========================================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Create virtual environment
echo "🐍 Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing dependencies..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
else
    echo "⚠️  No requirements.txt found, installing basic packages..."
    pip install pandas numpy requests pyyaml fastapi uvicorn pytest
fi

# Install package in development mode
echo "📦 Installing package in development mode..."
pip install -e .

# Create config from template if needed
if [ -f "config/config.template.yaml" ] && [ ! -f "config/config.yaml" ]; then
    echo "📝 Creating configuration file..."
    cp config/config.template.yaml config/config.yaml
fi

# Generate sample data
echo "📊 Generating sample data..."
python data/generate_sample_data.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 To run the demo:"
echo "   source venv/bin/activate  # if not already activated"
echo "   ./scripts/run_demo.sh"
echo ""
echo "📚 Documentation available at:"
echo "   docs/setup.md"
