"""Demo 1: Phoenix Tracing - See every LLM call and retrieval step."""

import os
from dotenv import load_dotenv
from phoenix.otel import register
from openinference.instrumentation.openai import OpenAIInstrumentor
from simple_rag import SimpleRAG, SAMPLE_DOCUMENTS

# Load environment variables
load_dotenv()

# ============================================================================
# STEP 1: Start Phoenix and register instrumentation
# ============================================================================
print("🔥 Setting up Phoenix tracing...")

# Register Phoenix - this configures OpenTelemetry to send traces to Phoenix
tracer_provider = register(
    project_name="phoenix-demo-rag",
    endpoint="http://localhost:6006/v1/traces"
)

# Instrument OpenAI - this automatically traces all OpenAI API calls
OpenAIInstrumentor().instrument(tracer_provider=tracer_provider)

print("✅ Phoenix tracing is now active!")
print("📊 View traces at: http://localhost:6006\n")

# ============================================================================
# STEP 2: Run sample queries - traces will be captured automatically
# ============================================================================

# Initialize RAG system
rag = SimpleRAG(SAMPLE_DOCUMENTS)

# Sample questions to demonstrate tracing
questions = [
    "What is Phoenix and what does it do?",
    "How does Phoenix use OpenTelemetry?",
    "What are the deployment options for Phoenix?",
    "Can you explain Phoenix experiments?",
    "What programming languages does Python support?",  # Less relevant doc
]

print("=" * 80)
print("Running RAG queries - traces will appear in Phoenix UI")
print("=" * 80)

for i, question in enumerate(questions, 1):
    print(f"\n🔍 Query {i}: {question}")
    result = rag.query(question, top_k=2)

    print(f"📄 Retrieved docs: {[doc['title'] for doc in result['retrieved_docs']]}")
    print(f"💬 Response: {result['response'][:150]}...")

    # Show retrieval scores
    for doc in result['retrieved_docs']:
        print(f"   - {doc['title']}: {doc['score']:.3f}")

print("\n" + "=" * 80)
print("✅ Demo complete!")
print("=" * 80)
print("\n📊 Now check the Phoenix UI at http://localhost:6006")
print("   - Click on 'Traces' to see all queries")
print("   - Click on any trace to see the full detail:")
print("     • The query embedding")
print("     • Retrieved documents with scores")
print("     • The prompt sent to OpenAI")
print("     • Token usage and cost")
print("     • Response latency")
print("\n💡 Tip: Look for the trace with lower relevance (Python question)")
print("   to see how Phoenix helps identify irrelevant retrievals!")
