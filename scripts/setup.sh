#!/bin/bash

echo "🔧 Setting up Azure Synapse Financial Crime Analysis Demo"
echo "======================================================="

# Check prerequisites
echo "📋 Checking prerequisites..."

check_command() {
    if ! command -v $1 &> /dev/null; then
        echo "❌ $1 is required but not installed."
        exit 1
    fi
}

check_command "python3"
check_command "pip3"

echo "✅ Prerequisites check passed"

# Create virtual environment
echo "🐍 Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Install in development mode
pip install -e .

# Create configuration from template
if [ ! -f "config/config.yaml" ]; then
    echo "📝 Creating configuration file..."
    cp config/config.template.yaml config/config.yaml
    echo "⚠️  Please edit config/config.yaml with your settings before running the demo"
fi

# Load sample data
echo "📊 Loading sample data..."
python data/generate_sample_data.py

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 To run the demo:"
echo "   ./scripts/run_demo.sh"
echo ""
echo "📚 Documentation available at:"
echo "   docs/setup.md"
