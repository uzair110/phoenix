#!/bin/bash

# Run all Phoenix demos in sequence

echo "🔥 Running All Phoenix Demos"
echo "============================="
echo ""
echo "This will run all 5 demos in sequence."
echo "Each demo will pause before continuing."
echo ""
read -p "Press Enter to start..."

# Check if Phoenix is running
echo ""
echo "📡 Checking if Phoenix is running..."
if curl -s http://localhost:6006/healthz > /dev/null 2>&1; then
    echo "   ✅ Phoenix is running"
else
    echo "   ❌ Phoenix is not running!"
    echo "   Please start Phoenix in another terminal:"
    echo "   phoenix serve"
    exit 1
fi

# Check for .env file
if [ ! -f .env ]; then
    echo ""
    echo "   ❌ .env file not found!"
    echo "   Please create .env and add your OpenAI API key"
    exit 1
fi

# Demo 1: Tracing
echo ""
echo "=================================="
echo "Demo 1: Tracing"
echo "=================================="
echo "This demo shows automatic tracing of LLM calls"
read -p "Press Enter to run..."
python 1_demo_tracing.py
echo ""
echo "✅ Demo 1 complete!"
echo "💡 Check http://localhost:6006/traces"
read -p "Press Enter to continue to Demo 2..."

# Demo 2: Evaluations
echo ""
echo "=================================="
echo "Demo 2: Evaluations"
echo "=================================="
echo "This demo runs quality evaluations"
read -p "Press Enter to run..."
python 2_demo_evaluations.py
echo ""
echo "✅ Demo 2 complete!"
read -p "Press Enter to continue to Demo 3..."

# Demo 3: Datasets
echo ""
echo "=================================="
echo "Demo 3: Datasets"
echo "=================================="
echo "This demo creates test datasets"
read -p "Press Enter to run..."
python 3_demo_datasets.py
echo ""
echo "✅ Demo 3 complete!"
echo "💡 Check http://localhost:6006/datasets"
read -p "Press Enter to continue to Demo 4..."

# Demo 4: Experiments
echo ""
echo "=================================="
echo "Demo 4: Experiments"
echo "=================================="
echo "This demo runs A/B test experiments"
echo "⚠️  This will take 5-8 minutes (makes multiple LLM calls)"
read -p "Press Enter to run..."
python 4_demo_experiments.py
echo ""
echo "✅ Demo 4 complete!"
echo "💡 Check experiment_results.csv"
read -p "Press Enter to continue to Demo 5..."

# Demo 5: Prompt Management
echo ""
echo "=================================="
echo "Demo 5: Prompt Management"
echo "=================================="
echo "This demo shows prompt versioning"
read -p "Press Enter to run..."
python 5_demo_prompt_management.py
echo ""
echo "✅ Demo 5 complete!"

# Summary
echo ""
echo "=================================="
echo "🎉 All Demos Complete!"
echo "=================================="
echo ""
echo "What you can do next:"
echo "1. Explore Phoenix UI: http://localhost:6006"
echo "2. Try the Playground (see 6_playground_guide.md)"
echo "3. Review generated files:"
echo "   - phoenix_qa_dataset.csv"
echo "   - phoenix_edge_cases.csv"
echo "   - experiment_results.csv"
echo ""
echo "Thank you for trying Phoenix! 🔥"
