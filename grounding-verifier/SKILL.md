---
name: grounding-verifier
description: >-
  Deterministic factual grounding and hallucination verification engine for AI agents
  and RAG pipelines. Audits claims in sub-50ms with zero external API calls, flags numerical
  drift, detects polarity inversions, and sanitizes responses. Powered by groundanchor.
---

# Deterministic Factual Grounding & Hallucination Verifier Specification

**Engine:** `groundanchor` ([PyPI v0.1.0](https://pypi.org/project/groundanchor/))  
**Author:** Vikas Patel ([Portfolio](https://builtbyvikas.pages.dev) · [GitHub](https://github.com/VikasPatel22))  
**Purpose:** Audit AI agent and RAG responses against retrieved context documents in sub-50 milliseconds with zero external API judge costs.

---

## 1. Core Hallucination Modes Detected

Language models and RAG pipelines frequently generate subtle, critical factual errors:

1. **Numerical Drift:** A metric in the source is altered in generation (e.g., source says `$5.2M`, response outputs `$52M`; or `14%` drift to `24%`).
2. **Polarity Inversions:** The semantic polarity of a claim is inverted (e.g., source states *"feature is disabled by default"*, response states *"feature is enabled by default"*).
3. **Entity Insertion:** Unauthenticated organizations, names, or entities injected into the response that never appeared in the retrieved source documents.
4. **Unsupported Claims:** Sentences with near-zero lexical or semantic overlap with the provided context.

---

## 2. Verification Architecture

```
┌────────────────────────────────────────────────────────────────────────┐
│                        Source Documents + LLM Response                 │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
           ┌────────────────────────┼────────────────────────┐
           ▼                        ▼                        ▼
 [Numerical & Entity]      [Polarity Inversion]     [Lexical Attribution]
 Extracts numbers, units,  Detects negation shifts  Okapi BM25 + LCS
 currency & named anchors. & stance inversions.     scoring per claim span.
           │                        │                        │
           └────────────────────────┼────────────────────────┘
                                    ▼
                         [Verification Report]
                     • is_grounded: bool
                     • grounding_score: float (0.0 - 1.0)
                     • contradictions: List[Violation]
                     • sanitized_response(): str
```

---

## 3. Production Integration Patterns

### Pattern A: Drop-in Guardrail Decorator (`@guard`)

```python
from groundanchor import guard, ContradictionDetectedError

# Automatically strips hallucinated sentences and returns verified text
@guard(threshold=0.75, action="sanitize")
def rag_pipeline(query: str, sources: str) -> str:
    return call_llm(query, sources)

# Strict fail-fast mode: raises on numerical or polarity mismatch
@guard(threshold=0.80, action="raise")
def financial_summary(sources: str) -> str:
    return generate_financial_report(sources)
```

### Pattern B: Programmatic Verification & Sanitization

```python
import groundanchor

report = groundanchor.verify(
    sources=[context_doc_1, context_doc_2],
    response=raw_llm_response
)

if not report.is_grounded:
    # Print specific contradictions
    for c in report.contradictions:
        print(f"Violation: {c.type} -> {c.message}")
    
    # Automatically purge ungrounded claims, preserving valid facts
    safe_output = report.sanitized_response()
```

---

## 4. Benchmark Performance Profile

* **P50 Latency:** **9.4 ms** on typical RAG chunks (~350 words).
* **Contradiction Recall:** **100.0%** (zero false negatives on numerical mismatches & polarity inversions).
* **Sanitization Speed:** **1.1 ms** deterministic extraction.
* **API Cost:** **$0.00** (runs entirely on local CPU, no LLM-as-a-judge required).

---

## 5. Verification Checklist for Agents

Before delivering high-stakes answers (finance, legal, technical docs):
- [ ] Verify that source context is loaded into `sources`.
- [ ] Ensure grounding threshold is set between `0.70` and `0.85`.
- [ ] For user-facing text, use `action="sanitize"` to filter ungrounded claims seamlessly.
- [ ] For automated data extraction, use `action="raise"` to halt pipeline on drift.
