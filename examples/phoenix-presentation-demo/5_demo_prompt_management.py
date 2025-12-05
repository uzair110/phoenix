"""Demo 5: Phoenix Prompt Management - Version control for prompts."""

import os
from dotenv import load_dotenv
from phoenix.client import Client
from openai import OpenAI

# Load environment variables
load_dotenv()

# ============================================================================
# STEP 1: Connect to Phoenix
# ============================================================================
print("🔥 Connecting to Phoenix...")

px_client = Client(endpoint="http://localhost:6006")
openai_client = OpenAI()

print("✅ Connected to Phoenix!")

# ============================================================================
# STEP 2: Create prompts (simulated - UI is recommended)
# ============================================================================
print("\n" + "=" * 80)
print("STEP 2: Prompt Management Demonstration")
print("=" * 80)

print("\n📝 In a real workflow, you would:")
print("   1. Go to Phoenix UI: http://localhost:6006/prompts")
print("   2. Click 'New Prompt'")
print("   3. Create your prompt with variables")
print("   4. Test it in the Playground")
print("   5. Save and tag versions")
print()
print("For this demo, we'll show how to USE prompts from code.")

# ============================================================================
# STEP 3: Define prompt templates locally
# ============================================================================
print("\n" + "=" * 80)
print("STEP 3: Prompt Templates (Version Control)")
print("=" * 80)

# Version 1: Basic prompt
PROMPT_V1 = """Answer the question based on the context.

Context: {context}

Question: {question}

Answer:"""

# Version 2: More explicit instructions
PROMPT_V2 = """You are a helpful assistant. Answer the question using ONLY the information in the context provided.

If the answer cannot be found in the context, respond with: "I don't have enough information to answer that question."

Context:
{context}

Question: {question}

Provide a clear, concise answer:"""

# Version 3: With chain-of-thought
PROMPT_V3 = """You are a helpful assistant. Follow these steps:

1. Read the context carefully
2. Identify relevant information for the question
3. Formulate a clear answer based ONLY on the context
4. If information is missing, state that clearly

Context:
{context}

Question: {question}

Let's think step by step:"""

prompts = {
    "v1_basic": PROMPT_V1,
    "v2_explicit": PROMPT_V2,
    "v3_cot": PROMPT_V3,
}

print("\n📚 Prompt versions defined:")
for version, prompt in prompts.items():
    print(f"\n   {version}:")
    print(f"   {prompt[:100]}...")

# ============================================================================
# STEP 4: Test different prompt versions
# ============================================================================
print("\n" + "=" * 80)
print("STEP 4: Testing prompt versions")
print("=" * 80)

test_context = """Phoenix is an open-source AI observability platform designed for
experimentation, evaluation, and troubleshooting. It provides tracing, evaluation,
datasets, experiments, playground, and prompt management capabilities."""

test_question = "What is Phoenix?"

print(f"\n🔍 Question: {test_question}")
print(f"📄 Context: {test_context[:80]}...\n")

results = {}

for version, template in prompts.items():
    print(f"\n{'='*60}")
    print(f"Testing: {version}")
    print('='*60)

    # Format the prompt
    formatted_prompt = template.format(
        context=test_context,
        question=test_question
    )

    # Call OpenAI
    response = openai_client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": formatted_prompt}
        ],
        temperature=0.7,
    )

    answer = response.choices[0].message.content
    results[version] = answer

    print(f"💬 Response: {answer}")
    print(f"🎫 Tokens: {response.usage.total_tokens}")

# ============================================================================
# STEP 5: Compare results
# ============================================================================
print("\n" + "=" * 80)
print("STEP 5: Prompt Version Comparison")
print("=" * 80)

for version, answer in results.items():
    print(f"\n{version}:")
    print(f"  {answer[:150]}...")

# ============================================================================
# STEP 6: Demonstrate programmatic prompt fetching
# ============================================================================
print("\n" + "=" * 80)
print("STEP 6: Programmatic Prompt Management")
print("=" * 80)

print("\n💡 Best Practice: Store prompts in Phoenix, fetch from code")
print("\nExample code for production:")
print("""
from phoenix.client import Client

# In your application
px_client = Client()

# Fetch the production prompt
prompt_template = px_client.get_prompt(
    name="rag-system-prompt",
    version="production"  # or specific version like "v2"
)

# Use the prompt
formatted = prompt_template.format(
    context=retrieved_context,
    question=user_question
)
""")

# ============================================================================
# STEP 7: Benefits summary
# ============================================================================
print("\n" + "=" * 80)
print("BENEFITS OF PROMPT MANAGEMENT")
print("=" * 80)

print("""
✅ Version Control
   - Track all prompt changes over time
   - Rollback to previous versions if needed
   - See what changed between versions

✅ Collaboration
   - Non-technical team members can edit prompts
   - No code changes needed for prompt updates
   - Test in Playground before deploying

✅ Environment Management
   - Different prompts for dev/staging/prod
   - A/B test prompt variations
   - Gradual rollout of new prompts

✅ Auditability
   - See who changed what and when
   - Link prompt versions to performance metrics
   - Understand impact of prompt changes

✅ Reusability
   - Share prompts across multiple applications
   - Centralized prompt library
   - Consistent prompt quality
""")

# ============================================================================
# STEP 8: Next steps
# ============================================================================
print("\n" + "=" * 80)
print("NEXT STEPS")
print("=" * 80)

print("\n📊 To use Prompt Management in Phoenix:")
print("   1. Visit: http://localhost:6006/prompts")
print("   2. Create a new prompt with your template")
print("   3. Add variables (e.g., {{context}}, {{question}})")
print("   4. Test in the Playground")
print("   5. Save and tag (e.g., 'production', 'v2.1')")
print("   6. Fetch from code using px_client.get_prompt()")

print("\n💡 Tip: Combine with experiments!")
print("   - Run experiment with prompt v1")
print("   - Run experiment with prompt v2")
print("   - Compare evaluation metrics")
print("   - Deploy the winner to production")

print("\n✅ Demo complete!")
