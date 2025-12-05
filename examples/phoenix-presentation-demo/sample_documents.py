"""Sample documents for RAG demonstration."""

SAMPLE_DOCUMENTS = [
    {
        "id": "doc_1",
        "title": "Phoenix Overview",
        "content": """Phoenix is an open-source AI observability platform designed for
        experimentation, evaluation, and troubleshooting. It provides tracing, evaluation,
        datasets, experiments, playground, and prompt management capabilities for LLM applications."""
    },
    {
        "id": "doc_2",
        "title": "Phoenix Tracing",
        "content": """Phoenix tracing uses OpenTelemetry to capture every LLM call, retrieval,
        and agent step in your application. It supports automatic instrumentation for LangChain,
        LlamaIndex, DSPy, and direct OpenAI calls."""
    },
    {
        "id": "doc_3",
        "title": "Phoenix Evaluation",
        "content": """Phoenix includes built-in evaluators for hallucination detection,
        response relevance, toxicity checking, and RAG-specific metrics like retrieval
        relevance. You can run evaluations on historical traces using LLM-as-a-judge."""
    },
    {
        "id": "doc_4",
        "title": "Phoenix Experiments",
        "content": """Phoenix Experiments allow you to systematically test different prompts,
        models, and retrieval strategies. You can compare GPT-4 vs Claude, test prompt
        variations, and make data-driven decisions based on evaluation metrics."""
    },
    {
        "id": "doc_5",
        "title": "OpenTelemetry Benefits",
        "content": """Phoenix is OpenTelemetry native, which means no vendor lock-in,
        integration with existing infrastructure, cross-language support, and compliance
        with industry standards. You can send traces to multiple backends simultaneously."""
    },
    {
        "id": "doc_6",
        "title": "Deployment Options",
        "content": """Phoenix can be deployed locally for development, in Docker containers,
        on Kubernetes using Helm charts, or used as a managed cloud service. It supports
        SQLite for development and PostgreSQL for production."""
    },
    {
        "id": "doc_7",
        "title": "Python Programming",
        "content": """Python is a high-level programming language known for its simplicity
        and readability. It supports multiple programming paradigms and has a vast ecosystem
        of libraries for web development, data science, and machine learning."""
    },
    {
        "id": "doc_8",
        "title": "Machine Learning Basics",
        "content": """Machine learning is a subset of artificial intelligence that enables
        systems to learn and improve from experience. Common techniques include supervised
        learning, unsupervised learning, and reinforcement learning."""
    },
]
