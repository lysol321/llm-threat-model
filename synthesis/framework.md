# LLM Threat Modeling Framework

**Version:** 1.13 (December evidence update)
**Date:** 2026-12-10
**Status:** Living document — v1.13 reviewed corpus; deployment-specific assessment required
**Framework target:** Pilot-ready: 3-person engineering team, no ML security expertise, completes assessment in under 4 hours (design target; not a measured time; the deployment tests the worksheet lists are follow-up work, and some need specialist skill)


## v1.13 Revision Notes (December Evidence Update — 2026-12-10)

Evidence window 2026-09-20 to 2026-12-10. Source ledger, reading method, limits and exclusions: `research/sources/Landscape-Update-2026-12.md` (summary: release manifest). Review record: `review/review-panel-2026-12-10.md`.

| Change | Type | Where |
|---|---|---|
| T11-RELAY evidence 1/5 → 4/5; risk overlay 4/8 → 8/12; "provisional" label removed | Revised rating and score | Taxonomy, risk matrix, worksheet, attack trees, surface catalog, SCN-23 |
| Category 11 evidence 3/5 → 4/5, following its relay sub-type | Revised rating | Taxonomy, README, structured data |
| Category 4 evidence held at 3/5: measured paid content placement in retrieval sources shows no attacker or loss | Rating held | Taxonomy; source note section 4 |
| Category 6 evidence 2/5 → 4/5 on provider-reported distillation campaigns against production models | Revised rating | Taxonomy, README, structured data; source note section 4 |
| Category 10 and T10-CUA evidence 2/5 → 3/5 and Category 14 evidence 2/5 → 3/5 on results from more than one independent lab; Category 7 evidence 2/5 → 3/5 on demonstrations against deployed commercial systems. The scale's 3/5 bar, both routes, applied to every item rated 2/5 | Revised rating | Taxonomy, README, structured data, risk matrix, playbook, quick reference, worksheet; source note section 4 |
| Agent configuration implant (4/5) and model-artifact template injection (3/5) | New Category 3 sub-types | Taxonomy, attack trees (Chain B extensions), surface catalog, worksheet 2.7 |
| Installed-artifact integrity, agent configuration as protected executable input, inference-engine administration, gateway and key hardening, memory substitutes, MCP issuer binding, adaptive evaluation, fallback-model inventory, monitor coverage | Extensions to existing controls; no new control IDs | Defense playbook "December extensions", quick reference, worksheet Section 2.7 rows, routing rows, BASE_RISK lookup and PARTIAL definitions (SC-DEF-1, SC-DEF-2, PI-DEF-1, PI-DEF-3, SKILL-DEF-1, CUA-DEF-1, RELAY-DEF-1, DET-DEF-3) |
| In-wild MCP server, agent extension, model hub, inference provider and key-theft cases (D44–D54) | Evidence and control extensions | Defense playbook "December extensions", taxonomy December update, quick reference |
| Sixth-search evidence (D57–D80): settings not enforced in shipped versions, tool-call markup executed from read content, configuration path variants, approval replies that change policy, gateway shared routing, tenant isolation in serving, open-web grounding and retrieval filters | Evidence and control extensions | Defense playbook "December extensions" (now also DATA-DEF-1, PI-DEF-2, PI-DEF-4 and AGENCY-DEF-2), worksheet December deployment checks, quick reference |
| Worksheet: how the December deployment checks fit around an assessment session (triggers and existing evidence in the session; tests carried as remediation items; not timed) | Usage note | Worksheet, purpose line and December deployment checks; release manifest caveats |
| Worksheet: two residual figures where a December test is pending (as rated, and if the tests pass); a HIGH residual caused only by pending tests is conditionally acceptable under a dated, signed test plan, and CRITICAL is not (owner decision, 2026-12-10); rows whose tests need specialist skill named; when to revisit a v1.12 assessment | Decision rule and usage note | Worksheet, Section 5.1, Appendix E Step 4 and December deployment checks; release manifest caveats |
| MCP requirements from CoSAI *MCP Security* v2.0, read at source (token passthrough, audience, loopback binding and origin checks, per-request authorization, size and delegation limits, elicitation, server inventory) | Control extension | Defense playbook "December extensions" (MA-DEF-1 / MA-DEF-3), worksheet MCP rows, quick reference; source note F08 |
| Agentic application requirements from OWASP *Securing Agentic Applications* V2, read at source (capability composition, fail-closed enforcement on every path, duplicate-key rejection, expiring approvals and catalog drift, run-time prompt and tool hashes, credentials out of model context, dedicated browser profile, destructive-operation blocks, containment snapshot, agent identity lifecycle) | Control extension | Defense playbook "December extensions" ("Agentic application guidance read at source"), worksheet December checks, quick reference; source note F10 |
| Seventh-search evidence (D81–D96): provider prompt-exposure incidents, a second field report of relay tampering, approval binding, retained tool output as recurring cost, behaviour that differs by inference stack | Evidence and control extensions | Defense playbook "December extensions" (now also DOS-DEF-1 / DET-DEF-2 and SC-DEF-4), worksheet December deployment checks, quick reference |
| Fallback/routed models and model-authored policy recorded as control-type confusions | New Category 13 notes | Taxonomy |
| Lab evidence for agent backdoors added to the SC-DEF-4 gap; Qwen3.8 follow-up (routify recall replicated independently, upload variant not) | Evidence, ratings unchanged | Playbook SC-DEF-4, Qwen source note |
| Wild_vs_Theory scale: the `quick-reference.md` wording governs and the worksheet's Appendix F table repeats it; category ratings follow the evidence for each category's own mechanism; Appendix F's provenance table names a service operator's report as primary for what the operator observed through its service | Rule decision | Quick reference, worksheet Appendix F, taxonomy, source note section 4, `scripts/test_corpus_coherence.py` |
| Two relay rules from the previous release replaced: the 1/5 cap on single-preprint evidence for T11-RELAY, and elevation only after replication in the assessed relay path | Rule change | Taxonomy T11-RELAY, risk-matrix relay row; both quoted in the source note, section 4 |
| Category 4 rating line: the label "4/5, same attack" for instruction-carrying RAG poisoning removed (it borrowed Category 1's evidence); Category 4 stays 3/5 | Revised path label | Taxonomy Category 4; source note section 4 |
| Worksheet carries every December playbook extension: December deployment checks table, SC-DEF-1 and SC-DEF-2 criteria, hosted-provider checklist, Appendix C brought in line with Section 3 | Worksheet sync | Assessment template |
| Two tabletop scenarios for the new Category 3 sub-types (41 total) | New scenarios | `evaluation/scenario-suite.json`, `evaluation/scenario-suite-results.md` |
| OWASP Top 10 for LLM Applications 2026 renumbering and widened entries | Mapping | Quick reference carries both editions and notes where added scope is assessed; taxonomy headings keep 2025 IDs with a note |
| EU AI Act dates after Regulation (EU) 2026/1744; first harmonised standard; US federal procurement order | Regulatory mapping | Risk matrix; `research/sources/EU-AI-Act-Enforcement-2026.md` corrected |
| Worksheet Section 4 evidence column for Prompt Injection and Excessive Agency corrected to 4/5, and their confidence label changed from MEDIUM to HIGH | Sync with September calibration (September sources not re-read) | Assessment template |
| MITRE ATLAS counts corrected to data release v2026.11 | Research note | `research/sources/MITRE-ATLAS.md`, `research/concepts/MITRE-ATLAS.md` |

Not changed: nine of the fourteen category ratings, the three canonical chains, control IDs, and the residual formula. The worksheet's December checks can lower a control rating, which raises an unchanged deployment's residual score relative to v1.12 (release manifest). SCN-23-RELAY's expected relay score is base 8, elevated 12. Its assessed outcome is unchanged because the scenario already scored the reachable Excessive Agency path at 16. No new field evidence was found for an in-the-wild agent worm, for ISC, or for the Qwen3.8 upload variant. Reports of attackers using agents as tools, and containment incidents without an external attacker, are out of scope (exclusions: source note).

## Component Update Notes (Agent-Tool Egress — 2026-10-26)

Component update inside the v1.12 release; `defense-playbook.md` and `threat-taxonomy.md` move to v1.12.

- SC-DEF-2 step 5: default-deny egress from agent tool runners, a host-provenance gate, metadata-endpoint and unprivileged-namespace blocks. Inference-container isolation alone does not cover model-chosen tool requests.
- SC-DEF-4 gains its first production case (Qwen3.8 model-recalled tool egress; no attacker is established) and Category 3 a matching sub-type, rated 3/5. The Cohere-only reconnaissance/upload variant is held at 2/5. Category ratings are unchanged.
- Category 13 records reasoning-trace monitoring as an alignment-based control.
- Category 2 adds goal-directed boundary circumvention (model-agnostic, 2/5) with an AGENCY-DEF-1 note. The Qwen3.8 incidents are split by mechanism: memorized egress stays in Category 3; workarounds of refused actions go to Category 2.
- Source record and confirmed/unconfirmed split: `research/sources/Qwen38-Agent-Egress-2026-10.md`. Scenario suite unchanged.

## v1.12 Revision Notes (Latest Research Integration — 2026-09-19)

- Extended existing controls to blocking-monitor record framing and approval binding to mutable executable dependencies.
- Made MEM-DEF-1 apply to ephemeral compaction/resume with authoritative user instructions, approvals and denials outside model-authored summaries.
- Extended DOS-DEF-1 through rejection/cancellation/abort cleanup and added revalidation for changed watermark/logit/sampling settings.
- Added four scored hypothetical scenarios (39 total), with unexecuted deployment verification plans clearly separated from corpus PASS.
- Preserved research limitations and existing evidence ratings; older MCP advisories remain backfill and CaMeLoT remains a watch item.
- Source/claim ledger: `research/sources/Latest-Development-Evidence-2026-09-19.json`; rationale: `research/sources/Latest-Development-Integration-2026-09-19.md`; verification: `review/research-integration-2026-09-19.md`.

## v1.11 Revision Notes (Assessment Corrections — 2026-09-19)

- Made PI-DEF-4 assessable at browser, SQL, command/code, filesystem and network consumers, including streaming and legitimate-case tests.
- Removed LOW shortcuts based on absent tools or trusted users; every reachable disclosure/execution path must be assessed.
- Separated factual data poisoning from instruction injection and added DATA-DEF-1 with dataset/source validation and recovery.
- Recorded explicit tabletop control ratings, selected risk scores, factors, residuals, decisions and owners; checks reject incomplete or inconsistent records.
- Added EU AI Act role/classification gates and synchronized README evidence, release metadata and generated HTML.
- See `review/corrections-2026-09-19.md` for verification scope and deliberate failing cases. These corrections do not certify deployed controls or introduce new incident evidence.

## v1.10 Revision Notes (Review and Landscape Update — 2026-09-15)

- Extended Chain A to sensitive reads, generated answers, outbound queries and renderer egress without model write tools.
- Separated evidence confidence from deployment risk; overlays inherit higher reachable-chain scores.
- Limited signing assurance to provenance/post-signing integrity; retained upstream and behavioral compromise risks.
- Corrected EchoLeak's evidence status, relay lookup drift, residual rounding and legal references.
- Added DOS-DEF-1 to the playbook, worksheet, matrix and operator triage.
- Scenario checks remain tabletop/corpus checks, not demonstrations of deployed control effectiveness.

- Integrated post-July primary reporting, MCP version-aware checks, normal-input memory poisoning, runtime/build dependencies, protected enforcement artifacts and independent execution evidence.
- Updated skill distribution confidence to 4/5 and broad memory demonstrations to 3/5; separated publication dates from older incidents. See `research/sources/Landscape-Update-2026-09.md`.

Historical revision notes below describe earlier releases; current scoring rules supersede their evidence gates.

## v1.9 Revision Notes (Agentic Trust-Boundary Integration — 2026-07-20)

This release resolves the findings in `review/red-team-2026-07-20-agentic-update.md`:

| Finding | Severity | Change |
|---|---|---|
| New controls were not assessable | HIGH | Integrated seven controls into Section 3.7, routing, PARTIAL definitions, base-risk lookup, and residual-risk workflow. |
| Agentic threats lacked scenario coverage | HIGH | Added nine scenarios for memory, skill retrieval/update, identity, computer use, session contamination, relay, representation, and capability disclosure. |
| HIGH overlays exceeded evidence gate | HIGH | Calibrated overlays to Wild_vs_Theory 1–2 and risk scores 4–10; named each elevation axis. |
| Structured/HTML model lagged prose | HIGH | Updated `threat-model-data.json` and regenerated the HTML model. |
| Release/version metadata was split | HIGH | Issued one v1.9 manifest and removed post-footer/mid-document version fragments. |
| Relay control overstated upstream assurance | HIGH | Distinguished relay accountability from provider-authenticated upstream authorization and documented the unresolved gap. |
| Foundation assets and subtype IDs were missing | MEDIUM | Added asset/assumption coverage and canonical IDs T01-SESSION through T11-RELAY. |

## v1.6 Revision Notes (Red-Team Sync — 2026-06-24)

This version resolves the red-team review findings in `review/red-team-2026-06-24.md`:

| Finding | Severity | Change |
|---------|----------|--------|
| Taxonomy numbering drift after ISC insertion | CRITICAL | Restored OWASP-aligned Categories 1–13 and moved ISC to Category 14; updated `Cat N` references. |
| ISC missing from operational workflow | CRITICAL | Added ISC to risk matrix, priority summary, quick reference, and assessment worksheet. |
| Risk tier contradictions | CRITICAL | Moved purchased PI template attack to High and Defense Control Type Confusion to Medium. |
| OWASP 2025 mapping drift | HIGH | Corrected DoS to LLM10:2025 Unbounded Consumption and clarified OWASP ID mapping. |
| Stale quick reference / status drift | HIGH | Synced quick reference and release status with current taxonomy. |

## v1.1 Revision Notes (from Round 2 adversarial stress-test)

This version addresses the Round 2 adversarial stress-test findings from the reviewer. Key changes:

| Finding | Severity | Change |
|---------|----------|--------|
| Invented probability estimates in attack trees | CRITICAL | Removed all synthetic probability figures; replaced with qualitative likelihood descriptors backed by source evidence |
| AIBOM identity verification has no trust anchor | CRITICAL | Added `key_verified_via` field and external trust anchor requirement to AIBOM schema |
| Defense effectiveness >90% claim unvalidated | HIGH | Removed unvalidated claim; added control type distinction (infrastructure vs. alignment) |
| RAG sanitization mechanism misaligned with pipeline | HIGH | Changed from "index-time" to "load-time" sanitization; specified actual sanitization operations |
| Chain C attack tree incomplete | HIGH | Added tool return value injection, N-agent propagation, system prompt contamination |
| HITL defense blind spot | HIGH | Revised HITL UX requirements to include context provenance in confirmation |
| Underground PI market absent | MEDIUM | Added purchased PI template sub-type; updated defense effectiveness against underground market |
| Defense independence assumption incorrect | MEDIUM | Distinguished infrastructure-enforced vs. alignment-based controls; revised effectiveness summary |
| AIBOM maintenance no operational trigger | MEDIUM | Added AIBOM freshness section with max age (90 days) and drift detection triggers |

## v1.2 Revision Notes (Pilot Unblock — Round 4 Reviewer)

This version addresses the pilot deployment blockers identified by the Round 4 reviewer:

| Finding | Severity | Change |
|---------|----------|--------|
| Scoring rubrics absent | HIGH (pilot blocker) | Added full scoring rubric appendix to assessment-template.md: decision trees for 1.1/1.2/1.4/1.5 ratings, worked example for infrastructure vs. alignment, explicit PARTIAL definitions, instruction density scoring, Section 5 decision framework for non-experts |
| No quick-reference artifact | HIGH (pilot blocker) | Created quick-reference.md: single-page summary of 14 threats, 3 attack chains, primary defenses with control types, Wild_vs_Theory scale |
| Wild_vs_Theory not embedded in framework docs | MEDIUM | Embedded Wild_vs_Theory inline in threat-taxonomy.md (Categories 1, 2, 3, 4, 9, 13) and defense-playbook.md (PI-DEF-1, AGENCY-DEF-1, AGENCY-DEF-2, SC-DEF-1) |
| "Most viable" Sigstore claim overstates | MEDIUM | Added caveat to SC-DEF-1: "most promising emerging path, not yet operational for typical HF deployments in 2026" |

**Remaining open items (not blocking pilot):**
- Chain C LangGraph walkthrough: assigned to Researcher — attack path architecturally unconfirmed (Wild_vs_Theory 2/5)
- EU AI Act Article 9 systemic risk threshold for DeepSeek/Qwen/MiniMax: unestablished — regulatory claims may be inflated

## v1.2 Revision Notes (Round 6 — Adversarial Review)

This version addresses the Round 6 adversarial review findings from the reviewer:

| Finding | Severity | Change |
|---------|----------|--------|
| Chain C MA-DEF-1 "HIGH if enforced architecturally" misleads for LangGraph default deployments | MEDIUM | Split Chain C effectiveness into three rows: DEFAULT LangGraph (MEDIUM), LangGraph WITH ToolCallWrapper enforced (HIGH), Other frameworks (MEDIUM). Added explicit caveat that ToolCallWrapper is NOT default in LangGraph. |
| Weight poisoning / backdoor attacks have no operational defense | MEDIUM | Added SC-DEF-4 (Weight-Level Trojan and Backdoor Defense Gap) documenting that AIBOM/Sigstore cannot detect behavioral backdoors; available mitigations only (sandboxing, network isolation, output monitoring). Added behavioral_backdoor_testing field to AIBOM schema. |
| Q4 2026 enforcement date unverified | LOW | Removed specific Q4 2026 date from synthesis.md; replaced with "Enforcement timeline unconfirmed as of June 2026 — monitor national market surveillance authority communications." |
| Calibration table residual scope drift | LOW | Removed stale “Qwen data routing GDPR exposure” calibration row from Wild_vs_Theory calibration table in synthesis.md |

---

## v1.2 Revision Notes (Round 5 — CSA Source Incorporated)

This version incorporates the CSA LLM Attack Chain 2026 source and the Round 8 LangGraph walkthrough findings that were not in the v1.1 release:

| Finding | Source | Change |
|---|---|---|
| CSA MCP/A2A protocol propagation not in framework | CSA Attack Chain 2026 (in sources/) | Added MCP and A2A as distinct propagation channels in Chain C attack tree and threat taxonomy Category 9 |
| Chain C missing LangGraph Send API sub-path | Round 8 LangGraph walkthrough | Added Send API / ToolCallWithContext as dispatch-level injection sub-path in Chain C |
| Chain C missing Command primitive sub-path | Round 8 LangGraph walkthrough | Added Command primitive as direct state injection sub-path in Chain C |
| Regulatory table scope drift in synthesis | Round 5 reviewer Finding 3 (LOW) | Wild_vs_Theory column removed from synthesis.md regulatory table; binary compliance indicators used |

## v1.3 Revision Notes (Round 12/13 Document Incorporation)

This version incorporates Round 12 research findings into framework documents (document incorporation gap, not new research):

| Finding | Source | Change |
|---------|--------|--------|
| Capability Withholding not in taxonomy | Round 12 research synthesis | Added Category 13 Addendum in threat-taxonomy.md: intentional CW (Wild_vs_Theory 1/5), accidental RLHF reward hacking (Wild_vs_Theory 3/5), RLHF supply chain poisoning external exploitability open question |
| Defense Interaction Analysis not in playbook | Round 12 research synthesis | Added Defense Interaction Analysis section (Defense Layer 6) in defense-playbook.md: 4 MEDIUM cascading conflicts documented; adversarial weaponization risk explicitly named |
| LLM-as-attack-vector scope note absent | Round 7 reviewer challenge (LOW priority) | Added scope boundary paragraph below: framework addresses LLM-as-target threats; adjacent LLM-as-attack-vector threats require separate organizational attention |

### Scope Boundary: LLM-as-Target vs. LLM-as-Attack-Vector

This framework addresses **LLM-as-target** threats: attacks that target the LLM system itself (prompt injection, supply chain compromise, data exfiltration, model extraction). These are threats *to* the organization deploying the LLM.

**Adjacent but out of scope:** This framework primarily addresses **LLM-as-target** threats. It includes OWASP LLM10:2025 Unbounded Consumption where the LLM deployment itself is exhausted or financially harmed. It does not fully cover broader **LLM-as-attack-vector** misuse where an adversary uses an LLM to harm third parties through phishing, disinformation, or other generated content. OWASP LLM09:2025 Misinformation and organization-specific content safety policies should be assessed separately for customer-facing generation and decision-support deployments.

---

## Executive Summary

This framework provides a complete, actionable threat model for LLM systems. It addresses the gap identified in Round 1 research: **taxonomies without kill chains are lists, not models**. Every threat in this framework connects to:

- **Attack trees** showing full kill chain sequences
- **Risk ratings** grounded in likelihood × impact with adversary capability context
- **Layered defenses** with ownership assignment and production constraint annotations
- **Regulatory mapping** (EU AI Act, GDPR, FTC) for compliance-driven prioritization
- **An engineering worksheet** that teams can apply directly to their own deployments

The framework covers 14 threat categories plus one Category 13 addendum across 3 critical risk tiers, 3 canonical attack chains with scoped agentic branches, and a defense playbook with explicit effectiveness ratings.

---

## Architecture of This Framework
```
LLM Threat Framework
├── framework.md               — This document (umbrella)
├── assumptions.md              — Explicit assumptions: LLM behavior, attacker, deployment, trust (NEW v1.4)
├── asset-inventory.md          — Explicit asset inventory: data, model, infrastructure, trust, IP (NEW v1.4)
├── attack-surface-catalog.md    — Explicit attack surface catalog: input, comm, supply chain, provider, exec (NEW v1.4)
├── threat-taxonomy.md          — Master threat catalog (14 categories + Category 13 Addendum)
├── attack-trees.md             — 3 canonical kill chains + scoped agentic branches + standalone trees
├── risk-matrix.md             — Likelihood × impact ratings + regulatory mapping
├── defense-playbook.md        — Layered defenses with ownership and constraints
├── assessment-template.md      — Engineering worksheet + scoring rubric appendix
└── quick-reference.md         — Single-page summary for non-experts
```

**Reading order for a 3-person team doing a 4-hour assessment:**

**Step 1 — Confirm what applies:**
1. Read `assumptions.md`. Use the verification checklist to confirm which assumptions match your deployment.
2. Read `asset-inventory.md`. Complete the asset checklist to identify what is present in your system.
3. Read `attack-surface-catalog.md`. Complete the surface checklist to confirm what is exposed.

**Step 2 — Assess threats:**
4. Start with `quick-reference.md` — understand the threats and defenses at a glance
5. Use `assessment-template.md` — work through Sections 1–6 with the scoring rubric appendix at hand
6. Reference `threat-taxonomy.md` — look up specific threats when you need details
7. Reference `defense-playbook.md` — look up specific defenses when planning mitigations
8. Reference `risk-matrix.md` — use for regulatory compliance mapping

---

## What Changed from Round 1 Research

This framework addresses the seven systemic weaknesses identified by the Reviewer:

| Round 1 Gap | Framework Response |
|---|---|
| Missing attack chains | Chain A (PI→Agency→Exfil), Chain B (Supply Chain), Chain C (Multi-Agent); each modeled with full kill chain nodes |
| Underestimated adversaries | Adversary capability tiers embedded in risk ratings; nation-state and criminal orgs explicitly considered |
| No defense ownership | Every defense tagged with [DEV] / [OPS] / [PROV]; ownership table in risk matrix |
| No production constraints | Latency, UX, expertise annotations on every defense in defense-playbook.md |
| Missing regulatory dimension | EU AI Act, GDPR, FTC mapping in risk-matrix.md; compliance section in assessment-template.md |
| Non-text injection underspecified | Category 10 (Non-Text Injection Vectors) in taxonomy; Chain A variants include structured data injection |
| Model extraction overstated | Risk matrix explicitly downgrades model extraction to LOW-MEDIUM for general models |

---

## Core Framework Principles

### Principle 1: Prompt Injection is the premier threat
Prompt injection tops every credible LLM threat ranking (OWASP LLM01:2025, MITRE ATLAS, Arcanum PI Taxonomy) because it exploits the fundamental value proposition of LLMs — instruction following — against the system. **RAG and fine-tuning do not eliminate this risk** because they operate at the training/output level, not the instruction hierarchy level.

**However:** RAG with context labeling + privilege separation reduces attack surface even if it doesn't eliminate exploitability. The goal is **reduction**, not false certainty.

### Principle 2: Excessive agency is the force multiplier
Without tool/use permissions, prompt injection generates misleading content. With agency, prompt injection becomes a remote-code-execution-equivalent. Every LLM deployment with tool permissions should treat **agency restriction as a first-order security control**, not an afterthought.

### Principle 3: Supply chain is a trust-but-verify problem
Organizations cannot fully audit closed-source models (OpenAI, Anthropic APIs). They can and must audit self-hosted models, fine-tuning pipelines, and model registry entries. **AIBOM is not optional** — it is the only scalable mechanism for supply chain accountability. The Minimum Viable AIBOM schema in `defense-playbook.md` is the starting point.

### Principle 4: Multi-agent systems compound everything
Single-agent prompt injection is locally harmful. Multi-agent context propagation turns a localized attack into a cascading failure. Organizations building multi-agent LLM systems must treat **context isolation as architectural security**, not implementation detail.

### Principle 5: Threat models without kill chains are marketing
A list of "LLM threats" without attack chain relationships tells engineers what to worry about but not how attacks actually unfold. This framework builds complete kill chains from initial access to final impact. Engineering teams need those chains to design defenses.

---

## Comparable Frameworks and Positioning

This threat model works alongside the established AI security and governance frameworks below. It uses them as source-backed references, then combines the pieces needed for this project: assets, assumptions, attack surfaces, attack chains, risk scoring, controls, evidence provenance, and scenario validation.

| Comparable framework | Primary role | How this framework uses it | Boundary / gap this framework fills |
|---|---|---|---|
| **OWASP Top 10 for LLM Applications 2025** | LLM / GenAI application vulnerability taxonomy: prompt injection, sensitive information disclosure, supply chain, poisoning, output handling, excessive agency, system prompt leakage, vector and embedding weaknesses, misinformation, and unbounded consumption. | Provides the baseline vulnerability categories and OWASP ID mapping used throughout the taxonomy and quick reference. | OWASP is a category list and mitigation guide, not a complete deployment-specific assessment workflow; this framework connects those categories to assets, surfaces, kill chains, risk scores, and controls. |
| **OWASP GenAI Security Project** | Umbrella community program for GenAI, LLM, agentic AI, and AI-driven application security guidance. | Provides the broader GenAI security context and emerging guidance families, including LLM, agentic, data, and MCP/tool security resources. | The umbrella is intentionally broad; this framework narrows it into a 4-hour engineering assessment path. |
| **MITRE ATLAS** | Adversary tactics, techniques, and procedures for AI-enabled systems, grounded in observed attacks and realistic red-team demonstrations. | Provides adversary-behavior language for prompt injection, AI supply chain compromise, model access, data/model poisoning, exfiltration, and impact paths. | ATLAS explains attacker behavior; this framework translates relevant TTPs into deployment worksheets, residual-risk decisions, and concrete defense ownership. |
| **NIST AI RMF + Generative AI Profile** | Governance, risk-management, TEVV, incident response, provenance, monitoring, and organizational risk controls. | Provides governance and compliance framing for assessment discipline, evidence handling, lifecycle risk management, and operational controls. | NIST is not a technical LLM attack taxonomy; this framework overlays OWASP/MITRE-style threat detail on top of the governance process. |
| **MAESTRO / agentic AI threat modeling** | Layered threat modeling for multi-agent and autonomous AI ecosystems. | Informs the treatment of inter-agent communication, orchestration boundaries, memory/context poisoning, tool use, and agent ecosystem risk. | MAESTRO is strongest for agentic systems; this framework also covers non-agentic LLM application risks, model/provider surfaces, and regulatory mapping. |
| **Microsoft Agentic AI Failure Mode Taxonomy** | Failure-mode taxonomy for agent safety and security, including memory poisoning and multi-agent communication failures. | Informs the agent-specific failure analysis behind memory/context, confidentiality, integrity, availability, and multi-agent propagation concerns. | The Microsoft taxonomy identifies failure modes; this framework maps comparable failures into attack chains, controls, and worksheet decisions. |
| **OWASP Agentic AI / MCP guidance** | Emerging guidance for autonomous agents, tools, MCP servers, third-party tool integration, and related runtime trust boundaries. | Informs tool poisoning, third-party MCP server risk, tool interference, prompt injection through tool descriptions, least privilege, and human-in-the-loop requirements. | MCP guidance is intentionally narrow to tool ecosystems; this framework treats MCP as one attack surface inside the broader deployment model. |
| **Classic STRIDE / PASTA / LINDDUN** | General-purpose threat-modeling methods for system, attack-path, and privacy analysis. | Useful as optional facilitation lenses for trust boundaries, data flows, spoofing, tampering, disclosure, denial of service, and privacy harms. | These methods are not LLM-native; this framework supplies the LLM-specific categories, assumptions, attack chains, and controls they lack. |

**Positioning statement:** OWASP provides the vulnerability categories; MITRE ATLAS provides adversary behavior; NIST provides governance structure; MAESTRO, Microsoft, and OWASP Agentic/MCP guidance cover agentic/tool failure modes. This framework combines those lenses into an evidence-backed assessment workflow with concrete scenarios, risk scoring, and mitigation mapping.

**Evidence-provenance rule for comparable frameworks:** Use official framework pages and primary standards documents as authority for category existence, scope, and definitions. Vendor blogs, implementation guides, and community commentary may explain mappings but must not carry risk ratings unless corroborated by primary or source-backed evidence.

Primary framework references:
- OWASP Top 10 for LLM Applications / OWASP GenAI Security Project: `https://owasp.org/www-project-top-10-for-large-language-model-applications`, `https://genai.owasp.org/llm-top-10`
- MITRE ATLAS: `https://atlas.mitre.org/`
- NIST AI RMF Generative AI Profile: `https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence`
- Microsoft Agentic AI Failure Mode Taxonomy announcement: `https://www.microsoft.com/en-us/security/blog/2025/04/24/new-whitepaper-outlines-the-taxonomy-of-failure-modes-in-ai-agents`
- OWASP Agentic AI / third-party MCP guidance: `https://genai.owasp.org/initiatives/agentic-security-initiative`, `https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0`
- Cloud Security Alliance MAESTRO overview: `https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro`

---

## Explicit Foundation (v1.4 Addition)

This framework makes three elements **explicit** that were previously implicit:

### Assumptions
Before assessing your system, confirm which assumptions apply. See `assumptions.md` — it enumerates 35+ explicit assumptions across LLM behavior, attacker capability, deployment topology, trust boundaries, and regulatory scope. **If an assumption doesn't match your deployment, the associated risk ratings may not apply.**

### Asset Inventory
Every threat model must answer "what exactly are we protecting?" The `asset-inventory.md` enumerates 50+ assets across data, model, infrastructure, trust boundary, and IP categories — with crown jewel prioritization, classification tags, and an asset-to-threat mapping. **Risk scores are meaningless without knowing which assets are present.**

### Attack Surface Catalog
Every threat requires a reachable attack surface. The `attack-surface-catalog.md` enumerates 60+ surfaces across input, communication, supply chain, provider API, and execution categories — with threat vectors, risk ratings, and a surface-to-threat matrix. **If a surface isn't present in your deployment, the associated threats don't apply.**

---

## Threat Priority Summary

### Critical (immediate action required)

| Threat | Risk Score | Primary Attack Chain | Primary Defense |
|---|---|---|---|
| Indirect PI → Excessive Agency → Data Exfiltration | **20** | Chain A | RAG labeling + minimal permissions |
| Supply Chain: Malicious Custom Inference | **20** (elevated) | Chain B | AIBOM + sandboxing |
| Multi-Agent Context Propagation | **20** (elevated) | Chain C | Context isolation |
| Internal Safety Collapse / Validator Harness | **20** | Cat 14 | Validator harness validation + semantic output safety |

### High (prioritize within current quarter)

| Threat | Risk Score | Primary Attack Chain |
|---|---|---|
| Direct Prompt Injection | 15 | Standalone |
| Purchased PI Template Attack | 15 | Direct PI variant |
| RAG Context Poisoning | 15 | Chain A variant |
| Excessive Agency (standalone) | 16 | AGENCY-DEF-1 + AGENCY-DEF-2 |
| Training Data Poisoning | 15 | Provider-side controls |
| LoRA/PEFT Adapter Swap | 15 (orgs with fine-tuning) | Registry controls |
| Embedding Inversion | 15 (if personal data) | Provider-side |
| API Quota Exhaustion — Metered Enterprise API | 16 | Rate limiting, quota management |

### Medium (address in next planning cycle)

| Threat | Risk Score |
|---|---|
| System Prompt Extraction | 9 |
| Context Window Exhaustion DoS | 9 |
| API Quota Exhaustion — Standard API | 12 |
| Output Validation Failure | 9 |
| Image/Structured Data Injection | 8 |
| HITL Failures | 9 |
| Model Extraction (specialized models) | 9 |
| Defense Control Type Confusion | 12 |

---

## Defense Investment Guidance

For organizations with limited resources, defense investment should follow this priority order:

**Tier 1 (start here — highest priority):**
1. **Minimal permission scoping** — limits action authority; separately restrict sensitive reads, outbound queries, answers and renderer egress
2. **RAG context labeling** — distinguishes retrieved content from trusted instructions
3. **AIBOM maintenance** — enables supply chain accountability

**Tier 2 (once Tier 1 is solid):**
4. **Instruction hierarchy hardening** — makes direct PI harder to exploit
5. **Human-in-the-loop for high-risk actions** — limits damage if other controls fail
6. **Tool call audit logging** — enables incident response

**Tier 3 (for mature programs):**
7. **Custom inference code sandboxing** — prevents silent exfiltration
8. **Inter-agent context isolation** — breaks multi-agent kill chains
9. **Anomaly detection** — catches attacks that slip past preventive controls

**Conditional Tier 1 — Internal Safety Collapse (deployment-gated):**
If external parties can submit or shape any task/validator/data harness the LLM or agent executes (eval, fine-tuning, data-generation, code-repair, or autonomous-tool workflows), **ISC-DEF-1 (validator harness validation) is Tier 1 before pilot** — it ranks alongside minimal permission scoping for these deployments. ISC-DEF-2 (agentic loop visibility and rate limiting) is Tier 2 monitoring. ISC-DEF-3 (deployment-level ISC scanning) is provider-side / model-owner work; deployers on a third-party API mark it N/A. Plain inference consumers with no attacker-shaped harness execution skip ISC controls (N/A). See `threat-taxonomy.md` Category 14 applicability boundary.

**Other deployment gates:** PI-DEF-4 is required before exposing outputs to executable or disclosure-capable consumers. DATA-DEF-1 is required before consequential use of changeable/external facts or training data. Sandboxing/egress and inter-agent authorization are prerequisites when the corresponding execution/propagation paths exist; the investment tiers do not defer a required boundary until a later maturity stage.

---

## Regulatory Landscape

| Regulation | Key Obligation | Primary Threat Connection |
|---|---|---|
| **EU AI Act (2024/1689)** | Article 9 risk management; Article 10 data governance; Article 13 transparency/instructions; Article 14 human oversight; Article 15 robustness/cybersecurity; Article 17 quality management | PI, Excessive Agency, Multi-Agent, Poisoning, ISC, supply chain validation |
| **GDPR (Article 17, 25, 32)** | Right to erasure for personal data; privacy by design; security of processing; breach notification | Embedding inversion, training data poisoning, cross-tenant leakage |
| **FTC AI Guidance** | Unfair or deceptive security practices; reasonable security measures | PI → exfiltration, output validation failures |

Map obligations only after determining jurisdiction, intended use, high-risk classification and entity role. Articles 9–15 concern high-risk system requirements; Articles 16/26 distinguish provider/deployer duties. GPAI-provider duties follow Articles 53–54, plus Article 55 for systemic risk; Article 50 transparency is separate. Record applicable dates/exemptions and unresolved classification with a legal/compliance owner. See `research/sources/Review-Corrections-2026-09-19.md`.

---

## Framework Maintenance

### Update triggers
- New OWASP LLM Top 10 release (annual)
- New MITRE ATLAS technique additions
- Major real-world incident (published post-mortem)
- New attack technique published (adversarial suffix, injection method)
- Regulatory change (EU AI Act implementing guidance, FTC enforcement action)

### Version history

| Version | Date | Changes |
|---------|------|---------|
| 1.13 | 2026-12-10 | December evidence update: relay tampering rescored (4/5, 8/12), agent configuration implant and model-artifact template sub-types, December control extensions, OWASP 2026 mapping, EU date corrections. |
| 1.12 | 2026-09-19 (component update 2026-10-26) | Monitor/approval integrity, compaction/resume authority, rejected-request cleanup, generation-configuration revalidation; Qwen3.8 agent-tool egress case. |
| 1.11 | 2026-09-19 | Output/data boundaries, complete tabletop records, legal scope gates and entry-point coherence. |
| 1.9 | 2026-07-20 | Integrated evidence-calibrated agentic trust-boundary subtypes, controls, worksheet routing, nine scenarios, structured/HTML synchronization, and one release manifest. |
| 1.8 | 2026-06-24 | Added comparable-framework positioning for OWASP LLM/GenAI, MITRE ATLAS, NIST AI RMF GenAI Profile, MAESTRO, Microsoft agentic failure taxonomy, OWASP Agentic/MCP guidance, and classic threat-modeling methods. |
| 1.7 | 2026-06-24 | Correction pass: residual-risk math fixed; EU AI Act mappings normalized; risk matrix base/elevated scores split; detection/operational-gap controls added to worksheet; defense tables normalized; release manifest added. |
| 1.6 | 2026-06-24 | Red-team sync: canonical taxonomy numbering restored, ISC threaded into operational workflow, OWASP 2025 IDs corrected, risk-tier contradictions fixed, quick reference and worksheet synced. |
| 1.5 | 2026-06-24 | New-research incorporation: slow-burn / temporal-accumulation PI, MosaicLeaks query-pattern / mosaic embedding leakage, MIRAGE visual indirect PI, skill-marketplace supply-chain compromise. |
| 1.4 | 2026-06-19 | Round refinements: Assumptions section, Asset Inventory section, and Attack Surface Catalog section made explicit so the framework defines what it assumes, protects, and exposes. |
| 1.3 | 2026-06-18 | Round 16 refinements: DoS impact split; Chain C Wild_vs_Theory structural evidence clarification; Capability Withholding addendum; Defense Interaction Analysis; LLM-as-attack-vector scope boundary. |
| 1.2 | 2026-06-17 | Round 6 and Round 5: MA-DEF-1 split rating; weight poisoning/backdoor defense gap; enforcement date removed; CSA MCP/A2A propagation; LangGraph Send API + Command primitive sub-paths. |
| 1.1 | 2026-06-17 | Round 2 adversarial stress-test fixes: removed invented probabilities, fixed AIBOM trust anchor, corrected RAG sanitization, extended Chain C, revised HITL UX, added underground PI market, clarified control types. |
| 1.0 | 2026-06-17 | Initial framework — addresses Reviewer Round 1 critiques |

### Next planned update
2027-03-10 or after a material deployment change

---

## Document Index

| Document | Path | Purpose |
|---|---|---|
| Framework (this doc) | `synthesis/framework.md` | Umbrella document, architecture, version history |
| **Assumptions (NEW v1.4)** | `synthesis/assumptions.md` | Explicit assumptions: LLM behavior, attacker capability, deployment topology, trust boundaries, regulatory scope |
| **Asset Inventory (NEW v1.4)** | `synthesis/asset-inventory.md` | Explicit asset inventory: data, model, infrastructure, trust boundary, IP assets with classification and ownership tags |
| **Attack Surface Catalog (NEW v1.4)** | `synthesis/attack-surface-catalog.md` | Explicit attack surface catalog: input, communication, supply chain, provider API, execution surfaces |
| Threat Taxonomy | `synthesis/threat-taxonomy.md` | Master threat catalog, 14 categories with cross-references, Wild_vs_Theory embedded |
| Attack Trees | `synthesis/attack-trees.md` | 3 canonical kill chains + scoped agentic branches + standalone attack trees |
| Risk Matrix | `synthesis/risk-matrix.md` | Likelihood × impact ratings, regulatory mapping, production constraints |
| Defense Playbook | `synthesis/defense-playbook.md` | Layered defenses by threat, ownership, effectiveness, control type |
| Assessment Template | `synthesis/assessment-template.md` | Engineering worksheet for self-audit + scoring rubric appendix |
| Quick Reference | `synthesis/quick-reference.md` | Single-page summary for non-expert teams |
| Research Synthesis | `research/synthesis.md` | Research foundation (red-teaming tooling, real-world incidents, capability withholding) |
| Reviewer Critiques | `review/` | All adversarial review rounds (rounds 1–18) |

---

**Framework prepared by:** Synthesizer (LLM Threat Modeling project)
**Date:** 2026-12-10
**Status:** Version 1.13 reviewed corpus; team-specific assessment and sign-off required
