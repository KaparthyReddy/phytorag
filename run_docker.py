from phytorag import PhytoRetriever, generate_advisory

queries = [
    "My wheat leaves have orange pustules and the crop is collapsing. What is it?",
    "I want to save water but not lose yield on corn. What irrigation strategies work?",
    "How do I use IoT sensors to detect crop stress before visible symptoms?",
]

r = PhytoRetriever(top_k=4)
print()
for i, q in enumerate(queries, 1):
    results  = r.retrieve_with_rerank(q, pool_k=10, final_k=4)
    advisory = generate_advisory(q, results)
    print(f"=== Query {i} ===")
    print(f'"{q}"')
    print(advisory)
    print()
