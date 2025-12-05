# Phoenix Playground Guide

The **Playground** is an interactive UI feature - you use it in the browser, not via code. This guide walks you through using it effectively.

## 🎮 Accessing the Playground

1. Start Phoenix: `phoenix serve`
2. Open browser: http://localhost:6006
3. Click **"Playground"** in the navigation menu

## ✨ Features

### 1. **Prompt Editor**
- Write and edit prompts in real-time
- Add variables using `{{variable}}` syntax
- Syntax highlighting and formatting

### 2. **Model Selection**
- Dropdown to switch between models:
  - OpenAI: GPT-4, GPT-3.5-turbo
  - Anthropic: Claude models
  - Others based on your configuration
- Compare responses from different models side-by-side

### 3. **Parameter Tuning**
- **Temperature**: 0.0 (deterministic) to 2.0 (creative)
- **Max Tokens**: Control response length
- **Top P**: Nucleus sampling
- **Frequency/Presence Penalty**: Reduce repetition

### 4. **Instant Testing**
- Type your prompt
- Click "Run"
- See response immediately
- Adjust and rerun

## 🔄 Common Workflows

### Workflow 1: Iterative Prompt Development

```
1. Write initial prompt in Playground
2. Test with sample input
3. Refine based on response
4. Test again
5. Repeat until satisfied
6. Save prompt to Prompt Management
```

### Workflow 2: Model Comparison

```
1. Open Playground
2. Click "Add Comparison Pane"
3. Set Pane 1: GPT-4
4. Set Pane 2: Claude 3
5. Same prompt in both
6. Click "Run All"
7. Compare responses side-by-side
```

### Workflow 3: Span Replay

```
1. Go to Traces view
2. Find an interesting/problematic trace
3. Click the trace to open details
4. Click "Replay in Playground"
5. Prompt loads with exact inputs from production
6. Modify and test improvements
7. Deploy fix when ready
```

## 💡 Tips for the Demo

### During Presentation:

**1. Show Basic Usage** (2 minutes)
```
- Open Playground
- Type: "Explain Phoenix in one sentence"
- Select GPT-3.5-turbo
- Click Run
- Show the response
```

**2. Demonstrate Model Comparison** (3 minutes)
```
- Add second pane
- Pane 1: GPT-3.5-turbo, temp=0.7
- Pane 2: GPT-4, temp=0.7
- Same prompt: "What are the benefits of OpenTelemetry?"
- Run both
- Point out differences in quality
```

**3. Show Parameter Impact** (2 minutes)
```
- Same prompt in two panes
- Pane 1: Temperature 0.0
- Pane 2: Temperature 1.5
- Run multiple times
- Show deterministic vs. creative responses
```

**4. Demonstrate Span Replay** (3 minutes)
```
- Switch to Traces view
- Pick a trace from demo_1 or demo_2
- Click "Replay in Playground"
- Show how it loads the exact prompt
- Make a modification
- Run to see improved result
```

## 📝 Sample Prompts to Try

### Example 1: RAG System Prompt
```
You are a helpful assistant that answers questions based on provided context.

Context:
{{context}}

Question: {{question}}

Instructions:
- Use ONLY information from the context
- If the answer isn't in the context, say "I don't know"
- Be concise and accurate

Answer:
```

### Example 2: Chain-of-Thought
```
Question: {{question}}

Let's solve this step by step:

1. First, let me understand what's being asked
2. Then, I'll identify the relevant information
3. Finally, I'll formulate a clear answer

Thinking:
```

### Example 3: Structured Output
```
Question: {{question}}

Provide your answer in this format:

**Short Answer:** [1 sentence]

**Detailed Explanation:** [2-3 sentences]

**Confidence:** [Low/Medium/High]

**Sources:** [What information you used]
```

## 🎯 Demo Script for Playground

**Live Demo Outline** (10 minutes total):

```
[MINUTE 0-1] Introduction
"Now let's look at the Playground - this is where you iterate on prompts fast."

[MINUTE 1-3] Basic Usage
1. Type a simple question
2. Select GPT-3.5
3. Run it
4. "See how easy that was? No code, instant feedback."

[MINUTE 3-5] Model Comparison
1. Add second pane
2. Load GPT-4 in second pane
3. Same prompt in both
4. Run
5. "Notice GPT-4 gives more detailed, accurate response. But it's more expensive."

[MINUTE 5-7] Temperature Demo
1. New prompt: "Write a creative story about AI"
2. Pane 1: temp=0.1
3. Pane 2: temp=1.8
4. Run multiple times
5. "Low temp = consistent. High temp = creative but varies."

[MINUTE 7-9] Span Replay
1. Go to Traces
2. Find trace from earlier demo
3. Click Replay
4. "This loads the exact production prompt. Now I can debug."
5. Modify prompt
6. Show improved output

[MINUTE 9-10] Wrap Up
"The Playground lets you iterate in seconds instead of minutes.
No deployments, no code changes, just rapid experimentation."
```

## 🚀 Advanced Features

### Variables
Use `{{variable}}` syntax for dynamic content:
```
Hello {{name}},

Based on your question about {{topic}}, here's my answer...
```

### Templates
Save frequently used prompts as templates:
1. Create prompt in Playground
2. Click "Save Template"
3. Name it (e.g., "RAG System Prompt")
4. Reuse across projects

### Batch Testing
Test multiple inputs at once:
1. Create CSV with test cases
2. Upload to Playground
3. Run prompt against all cases
4. Export results

## 📊 Metrics to Show

While in Playground, point out:
- **Token count** - "This tells you cost"
- **Latency** - "How long the response took"
- **Model version** - "Which exact model was used"
- **Cost estimate** - "Approximate API cost"

## ❌ Common Mistakes to Avoid

1. **Don't forget to save**: Changes in Playground aren't auto-saved
2. **Watch token limits**: Long prompts may exceed model limits
3. **Compare fairly**: Use same inputs when comparing models
4. **Note the environment**: Playground uses your API keys

## ✅ Pre-Demo Checklist

Before your presentation:
- [ ] Phoenix is running
- [ ] Playground loads without errors
- [ ] OpenAI API key is configured
- [ ] You've tested the Span Replay feature
- [ ] You have sample prompts ready to use
- [ ] Browser is zoomed appropriately for audience

## 🎬 Conclusion

The Playground is Phoenix's killer feature for rapid iteration. In your demo:
1. Emphasize **speed** - seconds vs. hours
2. Show **comparison** - test multiple approaches
3. Demonstrate **replay** - debug production issues
4. Highlight **collaboration** - non-engineers can use it

**Key Message**: "The Playground turns prompt engineering from guesswork into science."
