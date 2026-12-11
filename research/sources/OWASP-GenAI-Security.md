# OWASP GenAI Security Project

## Source Details
- **Type:** Community vulnerability taxonomy
- **URL:** https://genai.owasp.org/
- **Coverage:** LLM Top 10 (2023/24, 2025 and 2026 editions), cheat sheets, whitepapers, tools
- **Confidence:** High

## Key Claims
- OWASP LLM Top 10 2025 identifies Prompt Injection (LLM01) as the #1 most critical vulnerability — it is the most exploited vector in real-world attacks
- RAG and fine-tuning do NOT fully mitigate prompt injection vulnerabilities
- LLM06 Excessive Agency elevated in 2025 due to agentic AI proliferation (2025 numbering)
- LLM03 Supply Chain and LLM04 Model Poisoning are distinct but interrelated risks (2025 numbering)
- **Edition note (2026-12-10):** the IDs above are 2025-edition IDs. The 2026 edition (resource page dated 2026-08-03) renumbers the list: LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM04 Supply Chain, LLM05 Data and Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling. See `research/sources/Landscape-Update-2026-12.md` (F01).

## Relevance
Primary reference framework for LLM application threat modeling. The community-driven taxonomy is grounded in real-world incident data and practitioner red-team findings.

## Open Questions (from this source)
- Whether LLM01 defenses can achieve meaningful reduction without breaking functionality remains an open research area
- How to handle indirect prompt injection from trusted external data sources is not fully solved
