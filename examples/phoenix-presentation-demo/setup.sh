#!/bin/bash

# Phoenix Demo Setup Script

echo "🔥 Phoenix Demo Setup"
echo "===================="
echo ""

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Found: Python $python_version"

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3 -m venv venv
echo "   ✅ Virtual environment created"

# Activate virtual environment
echo ""
echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "   ✅ Activated"

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo "   ✅ Dependencies installed"

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo "   ✅ .env created"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your OpenAI API key!"
    echo "   Run: nano .env"
else
    echo ""
    echo "✅ .env file already exists"
fi

echo ""
echo "===================="
echo "✅ Setup Complete!"
echo "===================="
echo ""
echo "Next steps:"
echo "1. Add your OpenAI API key to .env file"
echo "2. Start Phoenix in a separate terminal:"
echo "   phoenix serve"
echo "3. Run the demos:"
echo "   python 1_demo_tracing.py"
echo ""
echo "For full instructions, see README.md"
