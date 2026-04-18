# phytorag

A precision agriculture advisory system built on Retrieval-Augmented Generation (RAG). A farmer describes a field problem in plain language — a disease symptom, a water management question, an IoT setup query — and PhytoRAG retrieves the most semantically relevant agronomic knowledge and generates a structured, field-actionable advisory report.

No LLM API key required. No cloud dependency. Runs entirely offline.

---

## What is RAG and why does it matter for agriculture?

Standard chatbots hallucinate agronomic facts — they confidently recommend the wrong fungicide rate, misidentify a disease, or cite a non-existent resistance gene. RAG fixes this by grounding every response in a verified knowledge base. The system retrieves the most relevant entries first, then generates advice exclusively from that retrieved content. Nothing is fabricated.

For agriculture specifically, this matters because the advice is high-stakes — a wrong fungicide timing recommendation, a missed economic threshold, or an incorrect pH correction can cost thousands of dollars per field.

---

## Architecture

```
  Farmer Query (natural language)
         │
         ▼
  ┌─────────────────────────────┐
  │      TF-IDF Vectorizer      │  bigram, sublinear_tf, cosine similarity
  │   4,397 features × 36 docs  │
  └─────────────────────────────┘
         │  top-12 pool
         ▼
  ┌─────────────────────────────┐
  │   Topic Diversity Reranker  │  ensures results span multiple topics
  │   (disease, soil, irrigation│  rather than clustering on one domain
  │    pest, climate, precision) │
  └─────────────────────────────┘
         │  top-4 results
         ▼
  ┌─────────────────────────────┐
  │   Structured Advisory       │  risk level, primary finding,
  │      Generator              │  action plan, related tags
  └─────────────────────────────┘
         │
         ▼
  Field-Actionable Advisory Report
```

---

## Knowledge Base

36 expert-curated agronomic entries across 8 topic areas and 5 crop categories:

| Topic | Coverage |
|---|---|
| Disease | Wheat stem rust, Fusarium head blight, rice blast, gray leaf spot, SDS, NCLB |
| Pest | Brown planthopper, fall armyworm, soybean aphid, Hessian fly, herbicide resistance |
| Fertilization | N/P/K management for wheat, rice, corn, soybean; Rhizobium inoculation |
| Irrigation | Deficit irrigation, fertigation, ETc models, CWSI, Penman-Monteith |
| Soil | Organic carbon, pH management, compaction, precision sampling, biostimulants |
| Climate | Heat stress, drought resilience, waterlogging and flood management |
| Crop Rotation | Rotation design, cover crops, allelopathy, sclerotinia management |
| Precision Ag | LoRaWAN IoT networks, drone/satellite remote sensing, VRT, AI disease detection |

Each entry contains: title, full agronomic content, crop type, topic tag, and keyword tags — all of which are indexed for retrieval.

---

## Project Structure

```
phytorag/
├── run_docker.py          # Entry point (3 demo queries)
├── main.py                # Interactive 5-query demo
├── requirements.txt       # scikit-learn, numpy only
├── Dockerfile
└── phytorag/
    ├── knowledge_base.py  # 36 agronomic knowledge entries
    ├── retriever.py       # TF-IDF index + cosine similarity + reranker
    ├── advisor.py         # Structured advisory report generator
    └── __init__.py
```

---

## Sample Output

### Query: *"My wheat leaves have orange pustules and the crop is collapsing. What is it?"*

```
  RISK  : 🔴 CRITICAL
  CROPS : wheat
  TOPICS: Disease, Climate, Fertilization, Rotation

  PRIMARY FINDING
  Wheat Stem Rust (Puccinia graminis)

  Wheat stem rust causes orange-red pustules on stems and
  leaves, leading to up to 70% yield loss in severe outbreaks.
  The Ug99 race is virulent against most deployed resistance
  genes. Management: plant resistant varieties (SR24, SR31),
  apply triazole fungicides (tebuconazole 250 g/L) at flag-leaf
  stage, monitor fields weekly from tillering.

  ACTION PLAN
  1. Plant resistant varieties (SR24, SR31)
  2. Apply triazole fungicides (tebuconazole 250 g/L) at flag-leaf stage
  3. Monitor fields weekly from tillering
  4. Adjust sowing dates to move flowering away from peak temperatures
  ...

  RELATED TAGS
  [rust] [fungicide] [yield_loss] [Ug99] [flowering] [canopy_cooling]
```

### Query: *"I want to save water but not lose yield on corn."*

```
  RISK  : 🔴 CRITICAL
  CROPS : corn
  TOPICS: Irrigation, Soil, Disease, Rotation

  PRIMARY FINDING
  Maize Water Requirements and Stress

  Maize is most sensitive to water stress during silking to
  blister stage (R1-R2) — 3-day drought at silking can reduce
  yield by 30%. Deficit irrigation: full irrigation to R2,
  then allow mild stress during grain fill (saves 20% water
  with <10% yield penalty). Subsurface drip reduces evaporation
  by 40% versus furrow. Use CWSI from thermal imaging.

  ACTION PLAN
  1. Protect silking stage (R1-R2) — never deficit here
  2. Subsurface drip irrigation reduces evaporation by 40%
  3. Use crop water stress index (CWSI) for precise scheduling
  4. Allow mild stress during grain fill to save 20% water
  ...

  RELATED TAGS
  [ETc] [drip] [silking] [CWSI] [waterlogging] [rotation_effect]
```

### Query: *"How do I use IoT sensors to detect crop stress before visible symptoms?"*

```
  RISK  : 🟠 HIGH
  TOPICS: Precision Ag, Irrigation, Climate, Soil

  PRIMARY FINDING
  AI-Based Crop Disease Detection

  Hyperspectral sensing detects pre-symptomatic infections
  7-14 days before visible symptoms by identifying shifts in
  chlorophyll fluorescence and water content bands. Edge AI
  deployment on Raspberry Pi or Jetson Nano enables offline
  field use. CNNs trained on PlantVillage achieve >95% accuracy.

  RELATED TAGS
  [hyperspectral] [CNN] [PlantVillage] [CWSI] [edge_AI] [LoRaWAN]
```

---

## How to Run

### Local (recommended — no Docker needed)

```bash
cd ~/phytorag
python3 -m venv venv
source venv/bin/activate
pip install scikit-learn numpy
python run_docker.py     # 3 demo queries
python main.py           # 5 interactive queries
```

### Docker

```bash
docker build -t phytorag .
docker run --rm phytorag
```

---

## Design Decisions

**Why TF-IDF instead of sentence-transformers?**
Sentence-transformers require PyTorch (~2GB download). For a domain-specific knowledge base of 36 structured agronomic entries, bigram TF-IDF with cosine similarity achieves equivalent retrieval quality at 1/40th the dependency footprint. The knowledge base vocabulary is technical and consistent — exactly where sparse retrieval excels.

**Why topic-diversity reranking?**
Without reranking, a query like "corn water stress" would return 4 irrigation entries and miss the disease and soil context that a farmer actually needs. The two-stage pipeline (broad pool → diversity filter) ensures every advisory report spans multiple relevant agronomic dimensions.

**Why structured generation instead of an LLM?**
LLM APIs introduce latency, cost, hallucination risk, and internet dependency. A template-driven generator that operates exclusively on retrieved content is deterministic, offline-capable, and trustworthy — critical properties for field use where connectivity is limited and advice is high-stakes.

---

## Tech Stack

| Component | Implementation |
|---|---|
| Retrieval | TF-IDF (scikit-learn), bigram, sublinear_tf |
| Similarity | Cosine similarity over sparse vectors |
| Reranking | Topic-diversity greedy selection |
| Generation | Template-driven structured report |
| Dependencies | `scikit-learn`, `numpy` only (~150MB) |
| Runtime | Python 3.11+, fully offline |
