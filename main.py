#!/usr/bin/env python3
"""
main.py — PhytoRAG: Precision Agriculture RAG Advisory System

Demonstrates the full retrieval-augmented advisory pipeline with
5 diverse farmer queries spanning different crops, issues, and contexts.
"""

from phytorag import PhytoRetriever, generate_advisory

DEMO_QUERIES = [
    "My wheat leaves have orange pustules and the crop is collapsing. What is it and how do I treat it fast?",
    "I want to save water but not lose yield on my corn. What irrigation strategies work best?",
    "Soybean fields not fixing nitrogen properly. Nodules look brown inside. What's going wrong?",
    "How do I set up IoT sensors to detect crop stress before I can see it with my eyes?",
    "My soil pH is 5.2 and I'm seeing aluminum toxicity. How do I fix it and what should I plant next?",
]

def banner():
    print()
    print("  ╔══════════════════════════════════════════════════════════╗")
    print("  ║   PhytoRAG — Precision Agriculture Advisory System      ║")
    print("  ║   Dense Retrieval · Agronomic Knowledge · Field Advice  ║")
    print("  ╚══════════════════════════════════════════════════════════╝")
    print()

def main():
    banner()
    retriever = PhytoRetriever(top_k=4)
    print()

    for i, query in enumerate(DEMO_QUERIES, 1):
        print(f"\n  ═══ QUERY {i}/{len(DEMO_QUERIES)} ═══════════════════════════════════════════")
        print(f"  \"{query}\"")
        print()

        results  = retriever.retrieve_with_rerank(query, pool_k=10, final_k=4)
        advisory = generate_advisory(query, results)
        print(advisory)

        if i < len(DEMO_QUERIES):
            input("\n  [Press Enter for next query...]\n")

    print("\n  PhytoRAG session complete.\n")


if __name__ == "__main__":
    main()
