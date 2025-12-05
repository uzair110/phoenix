# Phoenix Demo - Complete Feature Showcase

This demo comprehensively showcases all major Phoenix features mentioned in the presentation. Perfect for live demonstrations or self-guided learning.

## 🎯 What's Included

This demo covers:
- ✅ **Tracing** - See every LLM call and retrieval
- ✅ **Evaluation** - Automated quality checks
- ✅ **Datasets** - Version-controlled test sets
- ✅ **Experiments** - A/B testing prompts and models
- ✅ **Prompt Management** - Version control for prompts
- ✅ **Playground** - Interactive prompt engineering (UI-based)

## 📋 Prerequisites

- Python 3.10 or higher
- OpenAI API key
- 15-20 minutes for full demo

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### Step 2: Configure Environment

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-...
```

### Step 3: Start Phoenix

```bash
# In a separate terminal
phoenix serve
```

Phoenix will start at: http://localhost:6006

### Step 4: Run the Demos

Run demos in order (each builds on the previous):

```bash
# Demo 1: Tracing (5 minutes)
python 1_demo_tracing.py

# Demo 2: Evaluations (5 minutes)
python 2_demo_evaluations.py

# Demo 3: Datasets (3 minutes)
python 3_demo_datasets.py

# Demo 4: Experiments (8 minutes - makes LLM calls)
python 4_demo_experiments.py

# Demo 5: Prompt Management (3 minutes)
python 5_demo_prompt_management.py

# Demo 6: Playground (UI-based)
# See 6_playground_guide.md for instructions
```

## 📚 Demo Details

### Demo 1: Tracing (`1_demo_tracing.py`)

**What it shows:**
- Automatic instrumentation of OpenAI calls
- End-to-end RAG pipeline tracing
- Retrieval scoring and document selection
- Token usage and cost tracking

**What to look for in Phoenix UI:**
1. Go to http://localhost:6006/traces
2. See 5 traces appear
3. Click on any trace to see:
   - Query embedding
   - Retrieved documents with similarity scores
   - Full prompt sent to OpenAI
   - Response and token counts
   - Latency breakdown

**Key insight:** The last query ("Python programming") retrieves less relevant docs - Phoenix makes this visible!

---

### Demo 2: Evaluations (`2_demo_evaluations.py`)

**What it shows:**
- Hallucination detection using LLM-as-a-judge
- Relevance evaluation
- Batch evaluation on multiple responses
- Evaluation results attached to traces

**What to look for:**
1. Console output shows evaluation results
2. Check which responses are flagged as hallucinated
3. See explanations for each evaluation
4. Out-of-scope query (capital of France) should be caught

**Key insight:** Automated evals catch quality issues at scale that manual review would miss.

---

### Demo 3: Datasets (`3_demo_datasets.py`)

**What it shows:**
- Creating structured test datasets
- Uploading to Phoenix
- Organizing by category and difficulty
- Edge case datasets

**What to look for:**
1. Two CSV files created:
   - `phoenix_qa_dataset.csv` - 8 normal test cases
   - `phoenix_edge_cases.csv` - 3 edge cases
2. Phoenix UI at http://localhost:6006/datasets
3. Dataset versions and metadata

**Key insight:** Datasets enable systematic testing and regression prevention.

---

### Demo 4: Experiments (`4_demo_experiments.py`)

**What it shows:**
- A/B testing different models (GPT-3.5 vs GPT-4)
- Testing parameter variations (temperature)
- Running evaluations on all variants
- Statistical comparison

**What to look for:**
1. Console output compares 3 experiments:
   - Experiment A: GPT-3.5, temp=0.7 (baseline)
   - Experiment B: GPT-4-mini, temp=0.7
   - Experiment C: GPT-3.5, temp=0.3
2. Performance metrics (hallucination %, relevance %)
3. Winner announcement
4. `experiment_results.csv` with full data

**Key insight:** Data-driven decisions on prompt/model changes vs. guesswork.

---

### Demo 5: Prompt Management (`5_demo_prompt_management.py`)

**What it shows:**
- Version control for prompts
- Testing 3 prompt variations
- Comparing prompt effectiveness
- Best practices for production

**What to look for:**
1. Three prompt versions tested:
   - v1: Basic
   - v2: Explicit instructions
   - v3: Chain-of-thought
2. Response quality differences
3. Token usage variations

**Key insight:** Prompt management enables collaboration and safe deployments.

---

### Demo 6: Playground (UI-based)

**See:** `6_playground_guide.md` for detailed instructions

**What it shows:**
- Interactive prompt editing
- Real-time model comparison
- Parameter tuning
- Span replay from production traces

**Time needed:** 5-10 minutes of interactive exploration

---

## 🎤 Live Presentation Flow

If presenting live, follow this 20-minute flow:

### Minutes 0-5: Tracing
```bash
python 1_demo_tracing.py
```
- Run the script
- Switch to Phoenix UI
- Show traces appearing in real-time
- Click into one trace, walk through details
- Point out cost and latency metrics

### Minutes 5-8: Evaluations
```bash
python 2_demo_evaluations.py
```
- Run evaluations
- Show console output
- Highlight hallucination detection
- Explain LLM-as-a-judge concept

### Minutes 8-10: Datasets
```bash
python 3_demo_datasets.py
```
- Create datasets
- Show CSV output
- Explain versioning concept
- Preview in Phoenix UI

### Minutes 10-18: Experiments
```bash
python 4_demo_experiments.py
```
- Run 3 experiments (this takes ~5 min)
- Show comparison table
- Discuss winner
- Emphasize data-driven decisions

### Minutes 18-20: Playground
- Open Playground in browser
- Live demo model comparison
- Show span replay
- Wrap up with "rapid iteration" message

---

## 🔍 Understanding the RAG Application

The demo uses a simple RAG system (`simple_rag.py`):

**Components:**
1. **Document Store**: 8 sample documents about Phoenix
2. **Embedding Model**: SentenceTransformer (all-MiniLM-L6-v2)
3. **Retrieval**: Cosine similarity search
4. **Generation**: OpenAI GPT models
5. **Instrumentation**: OpenTelemetry via Phoenix

**Data Flow:**
```
User Query
    ↓
Embed Query → SentenceTransformer
    ↓
Retrieve Top-K → Similarity Search
    ↓
Build Prompt → Insert Context
    ↓
Generate Response → OpenAI API
    ↓
Return Answer
```

Every step is traced by Phoenix!

---

## 📊 Expected Results

### Tracing
- 5 traces in Phoenix UI
- Average latency: 1-3 seconds per query
- Token usage: 200-500 tokens per query
- Cost: ~$0.01 total

### Evaluations
- Factual rate: ~80-90%
- Relevance rate: ~70-80%
- Out-of-scope query should fail both

### Experiments
- GPT-4 typically outperforms GPT-3.5
- Lower temperature = more consistent
- Cost difference: GPT-4 ~10x more expensive

---

## 🐛 Troubleshooting

### Phoenix won't start
```bash
# Check if port 6006 is in use
lsof -i :6006

# Try a different port
phoenix serve --port 6007
```

### OpenAI API errors
```bash
# Verify API key is set
echo $OPENAI_API_KEY

# Check .env file exists and has key
cat .env
```

### Import errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Check Python version (need 3.10+)
python --version
```

### Demos run but no traces appear
```bash
# Check Phoenix is running
curl http://localhost:6006/healthz

# Verify endpoint in code matches
# Default: http://localhost:6006
```

### Evaluations fail
```bash
# Evaluations require OpenAI API access
# Ensure you have credits in your account
# GPT-4 models need appropriate tier access
```

---

## 💡 Customization Ideas

### Use Your Own Data
Replace `SAMPLE_DOCUMENTS` in `sample_documents.py` with your own documents:
```python
SAMPLE_DOCUMENTS = [
    {
        "id": "doc_1",
        "title": "Your Title",
        "content": "Your content here..."
    },
    # ... more docs
]
```

### Try Different Models
Edit demos to use different models:
```python
# In any demo file
result = rag.query(
    question,
    model="gpt-4",  # or "claude-3-sonnet", etc.
    temperature=0.7
)
```

### Add More Evaluators
```python
from phoenix.evals import ToxicityEvaluator, SummarizationEvaluator

toxicity_eval = ToxicityEvaluator(eval_model)
results = toxicity_eval.evaluate(df)
```

### Experiment with Retrieval
```python
# Try different top-k values
result = rag.query(question, top_k=5)  # More context

# Try different embedding models
rag.embedding_model = SentenceTransformer('all-mpnet-base-v2')
```

---

## 📖 Additional Resources

- **Phoenix Docs**: https://docs.arize.com/phoenix
- **Phoenix GitHub**: https://github.com/Arize-ai/phoenix
- **OpenInference**: https://github.com/Arize-ai/openinference
- **Slack Community**: Join for support and discussions

---

## 🎓 Learning Path

**Beginner** (30 minutes):
1. Run demo 1 (Tracing)
2. Explore Phoenix UI
3. Run demo 2 (Evaluations)

**Intermediate** (1 hour):
1. Run all demos in order
2. Explore Playground
3. Modify sample documents

**Advanced** (2+ hours):
1. Integrate with your own LLM app
2. Create custom evaluators
3. Set up production deployment
4. Explore embedding visualization

---

## ✅ Demo Checklist

Before your presentation:
- [ ] Phoenix installed and tested
- [ ] `.env` file configured with API key
- [ ] All demos run successfully at least once
- [ ] Phoenix UI accessible at localhost:6006
- [ ] Browser tabs prepared (Phoenix UI, code editor)
- [ ] Backup plan if internet fails (pre-recorded video)

---

## 🎬 Conclusion

This demo showcases Phoenix's complete feature set:
- **Tracing** - Visibility into LLM applications
- **Evaluation** - Automated quality measurement
- **Datasets** - Systematic testing
- **Experiments** - Data-driven iteration
- **Prompt Management** - Version control
- **Playground** - Rapid experimentation

**Key Message**: Phoenix transforms LLM development from guesswork into engineering.

---

## 📝 Questions?

If you have questions during setup or demo:
1. Check the troubleshooting section above
2. Review the Phoenix documentation
3. Ask in the Phoenix Slack community
4. Open an issue on GitHub

**Happy demoing!** 🔥
