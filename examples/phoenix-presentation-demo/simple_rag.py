"""Simple RAG application with Phoenix instrumentation."""

import os
from typing import List, Dict
from dotenv import load_dotenv
from openai import OpenAI
from sentence_transformers import SentenceTransformer
import numpy as np
from sample_documents import SAMPLE_DOCUMENTS

# Load environment variables
load_dotenv()


class SimpleRAG:
    """A simple RAG implementation using sentence transformers and OpenAI."""

    def __init__(self, documents: List[Dict[str, str]]):
        """Initialize the RAG system with documents.

        Args:
            documents: List of document dictionaries with 'id', 'title', and 'content'
        """
        self.documents = documents
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        # Generate embeddings for all documents
        self.doc_embeddings = self._generate_embeddings()

    def _generate_embeddings(self) -> np.ndarray:
        """Generate embeddings for all documents."""
        texts = [f"{doc['title']} {doc['content']}" for doc in self.documents]
        embeddings = self.embedding_model.encode(texts)
        return np.array(embeddings)

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, str]]:
        """Retrieve top-k relevant documents for a query.

        Args:
            query: User query
            top_k: Number of documents to retrieve

        Returns:
            List of relevant documents
        """
        # Generate query embedding
        query_embedding = self.embedding_model.encode([query])[0]

        # Calculate cosine similarity
        similarities = np.dot(self.doc_embeddings, query_embedding) / (
            np.linalg.norm(self.doc_embeddings, axis=1) * np.linalg.norm(query_embedding)
        )

        # Get top-k indices
        top_indices = np.argsort(similarities)[-top_k:][::-1]

        # Return top documents with scores
        results = []
        for idx in top_indices:
            doc = self.documents[idx].copy()
            doc['score'] = float(similarities[idx])
            results.append(doc)

        return results

    def generate_response(
        self,
        query: str,
        context_docs: List[Dict[str, str]],
        model: str = "gpt-3.5-turbo",
        temperature: float = 0.7
    ) -> str:
        """Generate a response using retrieved context.

        Args:
            query: User query
            context_docs: Retrieved documents
            model: OpenAI model to use
            temperature: Sampling temperature

        Returns:
            Generated response
        """
        # Build context from retrieved documents
        context = "\n\n".join([
            f"Document {i+1} ({doc['title']}):\n{doc['content']}"
            for i, doc in enumerate(context_docs)
        ])

        # Create prompt
        prompt = f"""Answer the question based on the context provided. If the answer cannot be found in the context, say "I don't have enough information to answer that."

Context:
{context}

Question: {query}

Answer:"""

        # Generate response
        response = self.openai_client.chat.completions.create(
            model=model,
            temperature=temperature,
            messages=[
                {"role": "system", "content": "You are a helpful assistant that answers questions based on the provided context."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    def query(
        self,
        question: str,
        top_k: int = 3,
        model: str = "gpt-3.5-turbo",
        temperature: float = 0.7
    ) -> Dict[str, any]:
        """Complete RAG pipeline: retrieve and generate.

        Args:
            question: User question
            top_k: Number of documents to retrieve
            model: OpenAI model to use
            temperature: Sampling temperature

        Returns:
            Dictionary with query, retrieved_docs, and response
        """
        # Retrieve relevant documents
        retrieved_docs = self.retrieve(question, top_k=top_k)

        # Generate response
        response = self.generate_response(
            question,
            retrieved_docs,
            model=model,
            temperature=temperature
        )

        return {
            "query": question,
            "retrieved_docs": retrieved_docs,
            "response": response
        }


if __name__ == "__main__":
    # Quick test
    rag = SimpleRAG(SAMPLE_DOCUMENTS)
    result = rag.query("What is Phoenix?")
    print(f"Query: {result['query']}")
    print(f"\nResponse: {result['response']}")
    print(f"\nRetrieved {len(result['retrieved_docs'])} documents")
