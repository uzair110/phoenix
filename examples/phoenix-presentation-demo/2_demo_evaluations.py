"""Demo 2: Phoenix Evaluations - Measure quality automatically."""

import os
import pandas as pd
from dotenv import load_dotenv
from phoenix.otel import register
from openinference.instrumentation.openai import OpenAIInstrumentor
from phoenix.evals import (
    HallucinationEvaluator,
    QAEvaluator,
    RelevanceEvaluator,
    OpenAIModel,
)
from simple_rag import SimpleRAG, SAMPLE_DOCUMENTS

# Load environment variables
load_dotenv()

# Set up Phoenix tracing
print("🔥 Setting up Phoenix...")
tracer_provider = register(project_name="phoenix-demo-evals")
OpenAIInstrumentor().instrument(tracer_provider=tracer_provider)

# ============================================================================
# STEP 1: Generate some RAG responses
# ============================================================================
print("\n" + "=" * 80)
print("STEP 1: Generating RAG responses")
print("=" * 80)

rag = SimpleRAG(SAMPLE_DOCUMENTS)

test_cases = [
    {
        "query": "What is Phoenix?",
        "expected": "Phoenix is an AI observability platform"
    },
    {
        "query": "Does Phoenix support OpenTelemetry?",
        "expected": "Yes, Phoenix is OpenTelemetry native"
    },
    {
        "query": "What is the capital of France?",  # Intentionally out of scope
        "expected": "Paris"
    },
]

results = []
for case in test_cases:
    print(f"\n🔍 Query: {case['query']}")
    result = rag.query(case['query'], top_k=2)

    # Extract context from retrieved docs
    context = "\n".join([doc['content'] for doc in result['retrieved_docs']])

    results.append({
        "query": result['query'],
        "response": result['response'],
        "context": context,
        "expected_answer": case['expected'],
        "retrieved_titles": [doc['title'] for doc in result['retrieved_docs']],
    })

    print(f"💬 Response: {result['response'][:100]}...")

# Convert to DataFrame for evaluation
df = pd.DataFrame(results)

# ============================================================================
# STEP 2: Run Hallucination Detection
# ============================================================================
print("\n" + "=" * 80)
print("STEP 2: Running Hallucination Detection")
print("=" * 80)

# Initialize evaluator with GPT-4
eval_model = OpenAIModel(model="gpt-4o-mini")
hallucination_evaluator = HallucinationEvaluator(eval_model)

print("\n🔍 Checking if responses are grounded in the provided context...")

# Run evaluation
hallucination_results = hallucination_evaluator.evaluate(
    df,
    query_column="query",
    output_column="response",
    context_column="context",
)

# Add results to dataframe
df['hallucination'] = hallucination_results['label']
df['hallucination_explanation'] = hallucination_results['explanation']

# Display results
print("\n📊 Hallucination Detection Results:")
print("-" * 80)
for idx, row in df.iterrows():
    status = "❌ HALLUCINATED" if row['hallucination'] == 'hallucinated' else "✅ FACTUAL"
    print(f"\nQuery: {row['query']}")
    print(f"Status: {status}")
    print(f"Explanation: {row['hallucination_explanation'][:150]}...")

# ============================================================================
# STEP 3: Run Relevance Evaluation
# ============================================================================
print("\n" + "=" * 80)
print("STEP 3: Running Relevance Evaluation")
print("=" * 80)

relevance_evaluator = RelevanceEvaluator(eval_model)

print("\n🔍 Checking if responses are relevant to the questions...")

relevance_results = relevance_evaluator.evaluate(
    df,
    query_column="query",
    output_column="response",
)

df['relevance'] = relevance_results['label']
df['relevance_explanation'] = relevance_results['explanation']

print("\n📊 Relevance Results:")
print("-" * 80)
for idx, row in df.iterrows():
    status = "✅ RELEVANT" if row['relevance'] == 'relevant' else "❌ IRRELEVANT"
    print(f"\nQuery: {row['query']}")
    print(f"Status: {status}")
    print(f"Explanation: {row['relevance_explanation'][:150]}...")

# ============================================================================
# STEP 4: Summary
# ============================================================================
print("\n" + "=" * 80)
print("EVALUATION SUMMARY")
print("=" * 80)

summary_df = df[['query', 'hallucination', 'relevance', 'retrieved_titles']]
print("\n", summary_df.to_string(index=False))

print("\n💡 Key Insights:")
print(f"   - Total responses: {len(df)}")
print(f"   - Hallucinations detected: {(df['hallucination'] == 'hallucinated').sum()}")
print(f"   - Irrelevant responses: {(df['relevance'] == 'irrelevant').sum()}")

print("\n📊 Check Phoenix UI to see evaluation results attached to traces!")
print("   Visit: http://localhost:6006")
