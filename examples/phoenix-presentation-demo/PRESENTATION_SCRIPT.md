# Phoenix Demo - Presentation Script

**Total Time:** 20-25 minutes (15 min demos + 5 min Q&A)

## 🎬 Pre-Presentation Checklist

**30 minutes before:**
- [ ] Run `./setup.sh` if not done already
- [ ] Verify `.env` has OpenAI API key
- [ ] Start Phoenix: `phoenix serve`
- [ ] Verify Phoenix UI loads: http://localhost:6006
- [ ] Close unnecessary applications
- [ ] Set browser zoom to 125% for visibility
- [ ] Test screen sharing
- [ ] Have backup plan ready (screenshots/video)

**5 minutes before:**
- [ ] Open terminals:
  - Terminal 1: Phoenix server (running)
  - Terminal 2: Demo scripts (ready)
- [ ] Open browser tabs:
  - Tab 1: Phoenix UI (http://localhost:6006)
  - Tab 2: Traces view (http://localhost:6006/traces)
  - Tab 3: Playground (http://localhost:6006/playground)
- [ ] Clear previous demo data (optional):
  ```bash
  rm -f *.csv
  ```

---

## 📋 Minute-by-Minute Script

### MINUTE 0-1: Introduction
**Script:**
> "Now for the fun part - let's see Phoenix in action. I'm going to demonstrate all six core features we discussed: tracing, evaluation, datasets, experiments, the playground, and prompt management. This is the same demo environment you can set up in 5 minutes on your laptop."

**Actions:**
- Show terminal with Phoenix running
- Show Phoenix UI homepage briefly
- Share screen with both terminal and browser visible

---

### MINUTE 1-6: Demo 1 - Tracing

**Script:**
> "First, tracing. I have a simple RAG application here - it retrieves documents and uses OpenAI to answer questions. Watch what happens when I add just 3 lines of Phoenix instrumentation."

**Actions:**
1. Show `simple_rag.py` briefly (10 seconds)
   ```python
   # Point to the RAG code
   "Here's a basic RAG app - retrieval, then generation."
   ```

2. Show `1_demo_tracing.py` instrumentation (20 seconds)
   ```python
   # Point to these lines
   register(project_name="phoenix-demo")
   OpenAIInstrumentor().instrument()
   ```
   > "That's it. Two lines. Now every LLM call is traced."

3. Run the demo (30 seconds)
   ```bash
   python 1_demo_tracing.py
   ```
   > "I'm running 5 questions through the RAG system."

4. Switch to Phoenix UI (3 minutes)
   - Navigate to Traces view
   > "See these traces appearing? Each one is a complete record of what happened."

   - Click on one trace
   > "Let's dive into this one. Here's the user query... the documents retrieved with similarity scores... the exact prompt sent to OpenAI... and the response."

   - Point out specific elements:
     - Input/Output tab: "The question and answer"
     - Attributes: "Model used, temperature, all parameters"
     - Metadata: "Token usage - 387 tokens, cost $0.0006"
     - Timeline: "Latency breakdown"

   > "This is visibility you've never had before. No more black boxes."

**Time check: 6 minutes**

---

### MINUTE 6-10: Demo 2 - Evaluation

**Script:**
> "Tracing shows *what happened*. Evaluation shows *how good it was*. Let's automatically check these responses for hallucinations."

**Actions:**
1. Run evaluation demo (30 seconds)
   ```bash
   python 2_demo_evaluations.py
   ```
   > "This will generate responses and run two evaluators - hallucination detection and relevance checking."

2. Watch output scroll (2 minutes)
   - Point out as it runs:
   > "See here - it's using GPT-4 as a judge to evaluate each response... checking if the answer is grounded in the context... and rating relevance."

3. Show results (1.5 minutes)
   - Point to summary table:
   ```
   Query                          | Hallucination | Relevance
   What is Phoenix?               | factual       | relevant
   Capital of France?             | hallucinated  | irrelevant
   ```

   > "Notice this one - 'Capital of France' - it was marked as both hallucinated and irrelevant. Why? Because our document set is about Phoenix, not geography. The system correctly identified it answered outside its knowledge base."

   > "This is how you catch quality issues at scale. Run this on 10,000 conversations overnight."

**Time check: 10 minutes**

---

### MINUTE 10-12: Demo 3 - Datasets

**Script:**
> "To test systematically, you need datasets. Let me create one."

**Actions:**
1. Run dataset demo (20 seconds)
   ```bash
   python 3_demo_datasets.py
   ```

2. Show output (1 minute)
   > "I'm creating a versioned dataset with 8 test cases covering different categories - overview questions, technical questions, edge cases."

3. Show generated CSV (30 seconds)
   ```bash
   head phoenix_qa_dataset.csv
   ```
   > "Here's the dataset - questions, expected answers, metadata. Version controlled, ready for experiments."

**Time check: 12 minutes**

---

### MINUTE 12-18: Demo 4 - Experiments

**Script:**
> "Now the power move - experiments. I'm going to test 3 variations: GPT-3.5 baseline, GPT-4 for better quality, and GPT-3.5 with lower temperature for consistency. Same dataset, three approaches."

**Actions:**
1. Run experiment demo (10 seconds)
   ```bash
   python 4_demo_experiments.py
   ```
   > "This will take about 5 minutes - perfect time to explain what's happening."

2. Explain while it runs (4 minutes)
   > "For each variation, it's running every question through the RAG pipeline... generating responses... then evaluating each one for hallucinations and relevance."

   > "In production, you'd do this before deploying a prompt change. Want to know if your new prompt is actually better? Run an experiment. Data beats gut feeling."

   - Show progress as it runs:
     ```
     STEP 3: Running Experiment A (Baseline)
     STEP 4: Running Experiment B (Better Model)
     STEP 5: Running Experiment C (Lower Temperature)
     STEP 6: Evaluating all experiments
     ```

3. Show results (2 minutes)
   - Point to comparison table:
   ```
                      | Factual (%) | Relevant (%) | Total Score
   A_baseline_gpt35   | 85.0        | 80.0         | 82.5
   B_gpt4_mini        | 95.0        | 90.0         | 92.5
   C_low_temp_gpt35   | 87.5        | 82.5         | 85.0
   ```

   > "Clear winner: GPT-4. Better quality, but 10x the cost. Now you can make an informed decision - is the quality improvement worth the cost? That's engineering, not guesswork."

**Time check: 18 minutes**

---

### MINUTE 18-20: Demo 5 - Playground

**Script:**
> "Let me show you the fastest way to iterate - the Playground. This is all UI, no code needed."

**Actions:**
1. Navigate to Playground tab (10 seconds)
   > "Here's where non-engineers can test prompts."

2. Type a simple prompt (30 seconds)
   ```
   Prompt: "Explain Phoenix in one sentence"
   Model: GPT-3.5-turbo
   Temperature: 0.7
   ```
   - Click Run
   > "Type, click, instant result."

3. Add comparison pane (1 minute)
   - Click "Add Pane"
   - Set second pane to GPT-4
   - Same prompt
   - Click "Run All"

   > "Now I'm comparing GPT-3.5 and GPT-4 side by side. Same prompt, different models. See the quality difference? This took 30 seconds. No code, no deployment."

4. Show Span Replay (30 seconds)
   - Switch to Traces
   - Click on a trace
   - Click "Replay in Playground"

   > "This is my favorite feature. Take any production trace, replay it here, modify the prompt, test if your fix works. Debug production issues in seconds."

**Time check: 20 minutes**

---

### MINUTE 20-21: Prompt Management (Quick)

**Script:**
> "One more thing - prompt management. Think Git for prompts."

**Actions:**
1. Navigate to Prompts tab (if available) OR
2. Show the code example from demo 5

   > "Store prompts centrally, version them, tag for environments. Your product manager can update the prompt in the UI, tag it 'production', and all services pull the new version. No code deployment needed."

**Time check: 21 minutes**

---

### MINUTE 21-22: Wrap Up

**Script:**
> "Let's recap what we just saw in real-time:"

**Actions:**
- Show quick summary on screen or slides:

> "✅ **Tracing** - Complete visibility into every LLM call
> ✅ **Evaluation** - Automated quality checks at scale
> ✅ **Datasets** - Version-controlled test sets
> ✅ **Experiments** - Data-driven A/B testing
> ✅ **Playground** - Rapid iteration without code
> ✅ **Prompt Management** - Version control for prompts"

> "All of this is open-source. You can run it on your laptop right now. pip install arize-phoenix, phoenix serve, done."

**Time check: 22 minutes**

---

### MINUTE 22-25: Q&A

**Common Questions - Prepared Answers:**

**Q: "How hard is it to integrate Phoenix into an existing app?"**
> A: "If you're using OpenAI directly, it's literally 2 lines of code. LangChain or LlamaIndex? Same thing. The instrumentation is automatic. You saw it - register and instrument, done."

**Q: "Does Phoenix slow down my application?"**
> A: "Minimal overhead - typically <5ms added latency. Tracing is async, so it doesn't block your application. You can also configure sampling to trace only 10% in production if needed."

**Q: "Can I use this with Claude/Bedrock/other models?"**
> A: "Yes. Phoenix supports 30+ integrations - all major LLM providers, all major frameworks. It's built on OpenTelemetry, so it's vendor-agnostic."

**Q: "What about data privacy?"**
> A: "You self-host Phoenix. Your data never leaves your infrastructure. That's the whole point - no vendor lock-in, no data sharing."

**Q: "How much does it cost?"**
> A: "Phoenix itself is free and open-source. You pay for your LLM API calls and infrastructure to run Phoenix. There's also a managed cloud option if you don't want to manage servers."

**Q: "Can I export data from Phoenix?"**
> A: "Yes. Everything is exportable. CSV, parquet, via API. It's your data, you own it."

---

## 🎯 Key Messages to Emphasize

Throughout the demo, reinforce these points:

1. **Speed**: "Setup in 5 minutes, not 5 days"
2. **Openness**: "Open-source, self-hosted, your data"
3. **Standards**: "OpenTelemetry native - no vendor lock-in"
4. **Completeness**: "Everything you need, not pieced together"
5. **Real-world**: "This is production-ready, not a toy"

---

## ⚠️ Troubleshooting During Demo

**If Phoenix is slow:**
> "Production deployments use PostgreSQL for better performance. This demo uses SQLite for simplicity."

**If API call fails:**
> "Looks like OpenAI is having a moment. In production, you'd see this error traced in Phoenix with full context - that's actually helpful for debugging!"

**If evaluation takes too long:**
> "While this runs, let me show you the Playground..."

**If audience looks confused:**
> "Don't worry about memorizing this. The full demo code is open-source on GitHub. You can clone it and run it yourself in 5 minutes."

---

## 📊 Post-Demo Resources

**Show this slide at the end:**

```
🔗 Try Phoenix Yourself

📦 Install:  pip install arize-phoenix
🚀 Demo:     github.com/Arize-ai/phoenix
📚 Docs:     docs.arize.com/phoenix
💬 Slack:    [community link]
☁️  Cloud:    app.phoenix.arize.com

This entire demo setup: [your-github/phoenix-demo]
```

---

## ✅ Success Metrics

You nailed the demo if the audience:
- [ ] Saw traces appear in real-time
- [ ] Understood the hallucination detection
- [ ] Saw the experiment comparison
- [ ] Tried the Playground (or saw you use it)
- [ ] Asked questions about their use case
- [ ] Wants to try it themselves

---

## 🎓 Fallback Plan

If live demo fails completely:
1. Show pre-recorded video (record this demo beforehand)
2. Use screenshots from successful run
3. Walk through code in IDE instead
4. Focus on architecture and concepts

---

Good luck with your presentation! 🔥

Remember: **Energy and enthusiasm matter more than perfection.** If something breaks, use it as a teaching moment - "This is why we need observability!"
