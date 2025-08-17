# DesignQA Baseline ("Vanilla") Prompting Methodology

This excerpt describes what the “vanilla” or baseline prompting approach means, as implemented in the original DesignQA evaluation.

---

## 1. Retrieval & Compilation Subsets (Text-only)

- The entire text of the FSAE rulebook (140-page PDF, extracted to ~70k tokens in `rules_pdfplumber1.txt`) was placed directly into the prompt context.
- The model received:
  - A short preamble (design team context).
  - The full rulebook text, verbatim.
  - The question, in full (e.g., “What does rule V.1 state exactly?”).
- No retrieval or chunking: everything is available in context (“AllRules”).
- No downstream prompt engineering: only the generic system prompt was used.
- Output was expected as:
  - Retrieval: verbatim rule text only.
  - Compilation: comma-separated list of rule IDs only.

---

## 2. Dimension & Functional Performance Subsets (Image + Text)

- Again, the full rulebook was given in context (same as above).
- Plus, the image(s) (engineering drawing or FEA plot) attached as an input.
- The question included instructions to first reason via chain-of-thought, then output in the form:
Explanation: <your reasoning>
Answer: yes/no

- No prompt engineering, no formatting transforms—just default instruction behavior.

---

## 3. Definition & Presence Subsets (Visual Only, No Rulebook)

- The full rulebook text was NOT included in the prompt.
- The model was only given:
  - The preamble (“We are a student engineering team…”),
  - The images (multi-view CAD with highlight or close-up),
  - The question (“What is the name…?” or “Is the component visible? yes/no”).
- Outputs expected:
  - Definition: component name(s), freeform.
  - Presence: strictly “yes” or “no”.

---

## Summary: What “Vanilla” Means

1. No RAG, no retrieval tricks—all context is provided directly if the subset requires it.
2. No prompt engineering or insights shaping—use default prompts.
3. Exact formatting according to each subset’s evaluation metric.
4. No reuse of prior runs—every prompt is fresh and self-contained.

Following this faithfully will let us compare baseline performance to our enhanced, “insights-augmented” pipeline later.


