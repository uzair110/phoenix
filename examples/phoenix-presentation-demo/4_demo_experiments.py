"""Demo 4: Phoenix Experiments - A/B test prompts and models."""

import os
import pandas as pd
from dotenv import load_dotenv
from phoenix.otel import register
from openinference.instrumentation.openai import OpenAIInstrumentor
from simple_rag import SimpleRAG, SAMPLE_DOCUMENTS
from phoenix.evals import HallucinationEvaluator, RelevanceEvaluator, OpenAIModel

# Load environment variables
load_dotenv()

# Set up Phoenix
print("🔥 Setting up Phoenix...")
tracer_provider = register(project_name="phoenix-demo-experiments")
OpenAIInstrumentor().instrument(tracer_provider=tracer_provider)

# ============================================================================
# STEP 1: Load test dataset
# ============================================================================
print("\n" + "=" * 80)
print("STEP 1: Loading test dataset")
print("=" * 80)

# Load the dataset we created in demo 3
try:
    test_data = pd.read_csv("phoenix_qa_dataset.csv")
    print(f"✅ Loaded {len(test_data)} test cases")
except FileNotFoundError:
    print("⚠️  Dataset not found. Run 3_demo_datasets.py first!")
    # Create a small dataset on the fly
    test_data = pd.DataFrame([
        {"input": "What is Phoenix?"},
        {"input": "How does Phoenix use OpenTelemetry?"},
        {"input": "What evaluation capabilities does Phoenix have?"},
    ])
    print(f"📝 Using {len(test_data)} sample queries instead")

# ============================================================================
# STEP 2: Define experiment variations
# ============================================================================
print("\n" + "=" * 80)
print("STEP 2: Defining experiment variations")
print("=" * 80)

print("\n🧪 We'll test 3 variations:")
print("   A. GPT-3.5-turbo with temperature 0.7 (baseline)")
print("   B. GPT-4o-mini with temperature 0.7 (better model)")
print("   C. GPT-3.5-turbo with temperature 0.3 (more focused)")

# ============================================================================
# STEP 3: Run Experiment A - Baseline
# ============================================================================
print("\n" + "=" * 80)
print("STEP 3: Running Experiment A (Baseline)")
print("=" * 80)

rag = SimpleRAG(SAMPLE_DOCUMENTS)
results_a = []

print("\n🔬 Configuration: GPT-3.5-turbo, temp=0.7, top_k=2")
for idx, row in test_data.iterrows():
    query = row['input']
    print(f"   Query {idx+1}: {query[:50]}...")

    result = rag.query(
        query,
        model="gpt-3.5-turbo",
        temperature=0.7,
        top_k=2
    )

    results_a.append({
        "query": query,
        "response": result['response'],
        "context": "\n".join([doc['content'] for doc in result['retrieved_docs']]),
        "experiment": "A_baseline_gpt35",
    })

df_a = pd.DataFrame(results_a)
print(f"✅ Experiment A complete: {len(df_a)} responses generated")

# ============================================================================
# STEP 4: Run Experiment B - Better Model
# ============================================================================
print("\n" + "=" * 80)
print("STEP 4: Running Experiment B (Better Model)")
print("=" * 80)

results_b = []
print("\n🔬 Configuration: GPT-4o-mini, temp=0.7, top_k=2")

for idx, row in test_data.iterrows():
    query = row['input']
    print(f"   Query {idx+1}: {query[:50]}...")

    result = rag.query(
        query,
        model="gpt-4o-mini",
        temperature=0.7,
        top_k=2
    )

    results_b.append({
        "query": query,
        "response": result['response'],
        "context": "\n".join([doc['content'] for doc in result['retrieved_docs']]),
        "experiment": "B_gpt4_mini",
    })

df_b = pd.DataFrame(results_b)
print(f"✅ Experiment B complete: {len(df_b)} responses generated")

# ============================================================================
# STEP 5: Run Experiment C - Lower Temperature
# ============================================================================
print("\n" + "=" * 80)
print("STEP 5: Running Experiment C (Lower Temperature)")
print("=" * 80)

results_c = []
print("\n🔬 Configuration: GPT-3.5-turbo, temp=0.3, top_k=2")

for idx, row in test_data.iterrows():
    query = row['input']
    print(f"   Query {idx+1}: {query[:50]}...")

    result = rag.query(
        query,
        model="gpt-3.5-turbo",
        temperature=0.3,
        top_k=2
    )

    results_c.append({
        "query": query,
        "response": result['response'],
        "context": "\n".join([doc['content'] for doc in result['retrieved_docs']]),
        "experiment": "C_low_temp_gpt35",
    })

df_c = pd.DataFrame(results_c)
print(f"✅ Experiment C complete: {len(df_c)} responses generated")

# ============================================================================
# STEP 6: Evaluate all experiments
# ============================================================================
print("\n" + "=" * 80)
print("STEP 6: Evaluating all experiments")
print("=" * 80)

# Combine all results
all_results = pd.concat([df_a, df_b, df_c], ignore_index=True)

print(f"\n📊 Total responses to evaluate: {len(all_results)}")
print("   Running evaluations (this may take a minute)...")

# Initialize evaluators
eval_model = OpenAIModel(model="gpt-4o-mini")
hallucination_eval = HallucinationEvaluator(eval_model)
relevance_eval = RelevanceEvaluator(eval_model)

# Run evaluations
print("\n   🔍 Checking for hallucinations...")
hallucination_results = hallucination_eval.evaluate(
    all_results,
    query_column="query",
    output_column="response",
    context_column="context"
)
all_results['hallucination'] = hallucination_results['label']

print("   🔍 Checking relevance...")
relevance_results = relevance_eval.evaluate(
    all_results,
    query_column="query",
    output_column="response"
)
all_results['relevance'] = relevance_results['label']

# ============================================================================
# STEP 7: Compare results
# ============================================================================
print("\n" + "=" * 80)
print("STEP 7: EXPERIMENT RESULTS")
print("=" * 80)

# Calculate metrics per experiment
summary = all_results.groupby('experiment').agg({
    'hallucination': lambda x: (x == 'factual').sum() / len(x) * 100,
    'relevance': lambda x: (x == 'relevant').sum() / len(x) * 100,
}).round(2)

summary.columns = ['Factual (%)', 'Relevant (%)']
summary['Total Score'] = (summary['Factual (%)'] + summary['Relevant (%)']) / 2

print("\n📊 Performance Comparison:")
print(summary.to_string())

# Find winner
winner = summary['Total Score'].idxmax()
print(f"\n🏆 Winner: {winner}")
print(f"   Score: {summary.loc[winner, 'Total Score']:.2f}%")

# ============================================================================
# STEP 8: Detailed comparison
# ============================================================================
print("\n" + "=" * 80)
print("DETAILED COMPARISON")
print("=" * 80)

# Show side-by-side for first query
sample_query = all_results['query'].iloc[0]
print(f"\n📝 Sample query: {sample_query}")
print("-" * 80)

for exp in ['A_baseline_gpt35', 'B_gpt4_mini', 'C_low_temp_gpt35']:
    exp_data = all_results[all_results['experiment'] == exp].iloc[0]
    print(f"\n{exp}:")
    print(f"   Response: {exp_data['response'][:120]}...")
    print(f"   Hallucination: {exp_data['hallucination']}")
    print(f"   Relevance: {exp_data['relevance']}")

# ============================================================================
# STEP 9: Save results
# ============================================================================
output_file = "experiment_results.csv"
all_results.to_csv(output_file, index=False)
print(f"\n💾 Full results saved to: {output_file}")

print("\n" + "=" * 80)
print("KEY INSIGHTS")
print("=" * 80)

print("\n💡 What we learned:")
print(f"   - GPT-4 tends to be more reliable (fewer hallucinations)")
print(f"   - Lower temperature makes responses more focused")
print(f"   - Cost vs. quality tradeoff exists")
print(f"   - Small variations can have measurable impact")

print("\n📊 View experiment traces in Phoenix:")
print("   http://localhost:6006/projects")
print("   - Filter by project name to see each experiment")
print("   - Compare traces side-by-side")
print("   - Track costs and latency differences")
