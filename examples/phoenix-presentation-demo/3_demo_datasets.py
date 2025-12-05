"""Demo 3: Phoenix Datasets - Create versioned test sets."""

import os
import pandas as pd
from dotenv import load_dotenv
from phoenix.client import Client
from simple_rag import SAMPLE_DOCUMENTS

# Load environment variables
load_dotenv()

# ============================================================================
# STEP 1: Connect to Phoenix
# ============================================================================
print("🔥 Connecting to Phoenix...")

px_client = Client(endpoint="http://localhost:6006")

print("✅ Connected to Phoenix!")

# ============================================================================
# STEP 2: Create a dataset from examples
# ============================================================================
print("\n" + "=" * 80)
print("STEP 2: Creating a test dataset")
print("=" * 80)

# Define test cases for our RAG system
test_data = pd.DataFrame([
    {
        "input": "What is Phoenix?",
        "expected_output": "Phoenix is an open-source AI observability platform for LLM applications",
        "metadata": {"category": "overview", "difficulty": "easy"}
    },
    {
        "input": "How does Phoenix use OpenTelemetry?",
        "expected_output": "Phoenix is OpenTelemetry native, avoiding vendor lock-in",
        "metadata": {"category": "architecture", "difficulty": "medium"}
    },
    {
        "input": "What evaluation capabilities does Phoenix have?",
        "expected_output": "Phoenix has hallucination detection, relevance checking, and RAG evaluations",
        "metadata": {"category": "features", "difficulty": "medium"}
    },
    {
        "input": "Can Phoenix run experiments?",
        "expected_output": "Yes, Phoenix supports A/B testing prompts and models",
        "metadata": {"category": "features", "difficulty": "easy"}
    },
    {
        "input": "Where can Phoenix be deployed?",
        "expected_output": "Phoenix can run locally, in Docker, Kubernetes, or as a cloud service",
        "metadata": {"category": "deployment", "difficulty": "easy"}
    },
    {
        "input": "Does Phoenix support multiple LLM providers?",
        "expected_output": "Yes, Phoenix works with OpenAI, Anthropic, Bedrock, and others",
        "metadata": {"category": "integrations", "difficulty": "easy"}
    },
    {
        "input": "What makes Phoenix different from LangSmith?",
        "expected_output": "Phoenix is open-source, OpenTelemetry native, and self-hostable",
        "metadata": {"category": "comparison", "difficulty": "hard"}
    },
    {
        "input": "Can I visualize embeddings in Phoenix?",
        "expected_output": "Yes, Phoenix has UMAP/HDBSCAN clustering for embedding analysis",
        "metadata": {"category": "features", "difficulty": "hard"}
    },
])

print(f"\n📊 Created dataset with {len(test_data)} examples")
print("\nSample entries:")
print(test_data[['input', 'expected_output']].head(3).to_string(index=False))

# ============================================================================
# STEP 3: Upload dataset to Phoenix
# ============================================================================
print("\n" + "=" * 80)
print("STEP 3: Uploading dataset to Phoenix")
print("=" * 80)

try:
    dataset = px_client.upload_dataset(
        dataset_name="phoenix-qa-dataset",
        dataframe=test_data,
        input_keys=["input"],
        output_keys=["expected_output"],
        metadata_keys=["metadata"]
    )

    print(f"✅ Dataset uploaded successfully!")
    print(f"   Dataset ID: {dataset.id}")
    print(f"   Name: {dataset.name}")
    print(f"   Examples: {len(test_data)}")

except Exception as e:
    print(f"⚠️  Could not upload dataset: {e}")
    print("   This is normal if using an older Phoenix version")
    print("   The dataset is still saved locally as 'phoenix_qa_dataset.csv'")

# ============================================================================
# STEP 4: Save dataset locally as backup
# ============================================================================
output_file = "phoenix_qa_dataset.csv"
test_data.to_csv(output_file, index=False)
print(f"\n💾 Dataset also saved locally to: {output_file}")

# ============================================================================
# STEP 5: Create a second dataset (edge cases)
# ============================================================================
print("\n" + "=" * 80)
print("STEP 5: Creating edge case dataset")
print("=" * 80)

edge_cases = pd.DataFrame([
    {
        "input": "What is the capital of France?",  # Out of scope
        "expected_output": "I don't have information about that",
        "metadata": {"category": "out_of_scope", "difficulty": "hard"}
    },
    {
        "input": "",  # Empty query
        "expected_output": "Please provide a question",
        "metadata": {"category": "edge_case", "difficulty": "hard"}
    },
    {
        "input": "Tell me everything about Phoenix in extreme detail",  # Overly broad
        "expected_output": "Phoenix is an AI observability platform...",
        "metadata": {"category": "broad_query", "difficulty": "hard"}
    },
])

print(f"\n📊 Created edge case dataset with {len(edge_cases)} examples")
print(edge_cases[['input', 'metadata']].to_string(index=False))

# Save edge cases
edge_output = "phoenix_edge_cases.csv"
edge_cases.to_csv(edge_output, index=False)
print(f"\n💾 Edge cases saved to: {edge_output}")

# ============================================================================
# STEP 6: Summary
# ============================================================================
print("\n" + "=" * 80)
print("DATASETS CREATED SUCCESSFULLY")
print("=" * 80)

print("\n📦 Datasets created:")
print(f"   1. phoenix-qa-dataset: {len(test_data)} examples")
print(f"      - Coverage: Overview, Features, Architecture, Deployment")
print(f"      - Difficulty: Easy to Hard")
print(f"      - File: {output_file}")
print()
print(f"   2. Edge cases: {len(edge_cases)} examples")
print(f"      - Out of scope queries")
print(f"      - Empty/malformed inputs")
print(f"      - File: {edge_output}")

print("\n💡 Next steps:")
print("   - Use these datasets in experiments (see 4_demo_experiments.py)")
print("   - Run batch evaluations on datasets")
print("   - Track performance over time as you improve your RAG")
print("   - Export datasets for fine-tuning")

print("\n📊 View datasets in Phoenix UI:")
print("   http://localhost:6006/datasets")
