# LLM Threat Taxonomy

**Version:** 1.13 (December evidence update)
**Status:** Living document — update quarterly or after major incidents

---

## Purpose
Master taxonomy of threats to LLM systems, organized by attack surface. Each entry links to associated attack trees, defenses, and regulatory mappings. This authoritative list prioritizes the threats that matter instead of cataloging every possibility.

---

## Threat Categories

> **OWASP edition note (v1.13):** The `LLMnn` IDs in the category headings below are OWASP Top 10 for LLM Applications **2025** IDs. The 2026 edition renumbers eight of the ten entries; only LLM01 and LLM02 keep their numbers (for example Excessive Agency is LLM03:2026 and Supply Chain is LLM04:2026). Category numbers 1–14 in this framework do not change. Both mappings are in `quick-reference.md`.

### Category 1: Prompt Injection (LLM01:2025 — OWASP)

**Priority: CRITICAL**
**Wild_vs_Theory: 4/5** — September provider reporting confirms field prompt injection stealing AI-wrapper keys (see `research/sources/Landscape-Update-2026-09.md`). EchoLeak individually remains 3/5: production demonstration, no customer impact reported.

Prompt injection is the manipulation of LLM behavior through crafted inputs that override system-level instructions. It is the premier threat to LLM deployments and is not fully mitigated by RAG, fine-tuning, or input filtering.

**Attack economics change (v1.1 update):** Prompt injection no longer requires moderate-to-high attacker sophistication. Pre-optimized PI templates and jailbreak-as-a-service are sold in underground markets. The expertise barrier for PI attacks has dropped to LOW — any attacker can purchase an optimized template. This fundamentally changes the threat model: PI attacks are no longer limited to skilled adversaries.

**Sub-types:**

| Sub-type | Description | Vector |
|---|---|---|
| Direct PI | User-supplied input explicitly instructs model to ignore system prompt | Chat input, API `messages` field |
| Indirect PI | Adversarial content embedded in external data the model retrieves (RAG, search results, documents) | RAG pipeline, document ingestion |
| Multi-turn PI | Injection spread across conversation turns, accumulating context | Multi-turn chat, agentic loops |
| Cross-context PI | Injection propagates between agents in multi-agent systems | Agent-to-agent messaging |
| Purchased PI Template | Pre-optimized PI/jailbreak template from underground market | Defeats pattern-based input filtering |

**Key insight (from Arcanum PI Taxonomy):** Attack surface extends to **any content the model parses** — text, documents, images, API responses, structured data, and retrieved contexts. Restricting analysis to "text input fields" dramatically underestimates the attack surface.

**Key update (v1.5 — Slow-Burn PI, Jun 2026):** Standard per-event PI detectors fail against slow-burn attacks where each step is individually below threshold. For multi-turn systems, the attack surface includes both the content of each turn and the **temporal accumulation** of context across turns. Detection requires proxy-side temporal analysis alongside per-turn input scanning.

**Underground PI Market impact (v1.1 addition):**
- Pattern-based input filtering is increasingly ineffective — purchased template variants evade detection
- Attack volume increases — automated tools generate thousands of PI template variants
- Economic model shifts — attacker cost is a subscription fee, not ML expertise
- Only ML-based detection and infrastructure-level controls (privilege separation) remain effective against purchased variants

**Instruction Hierarchy Attack Surface:**
```
1. System prompt (highest privilege)
2. Developer message / hardcoded instructions
3. User message (end-user input)
4. Retrieved context (RAG, external data)
5. Tool outputs (function call returns)
```
Indirect PI exploits the gap between retrieved context and user intent — the model cannot reliably distinguish "retrieved trusted content" from "injected instructions" at the same hierarchy level.

**Attack surface references:**
→ Attack Tree: `attack-trees.md#chain-a-indirect-pi-excessive-agency`
→ Defense: `defense-playbook.md#pi-defense`
→ Regulatory: `risk-matrix.md#eu-ai-act`

---

### Category 2: Excessive Agency (LLM06:2025 — OWASP)

**Priority: CRITICAL**
**Wild_vs_Theory: 4/5** — Confirmed field disclosure through AI wrappers supports the aggregate category; individual paths retain their own evidence ratings. See `research/sources/Landscape-Update-2026-09.md`.

LLM systems granted more agency (tool use, API calls, file write, data exfiltration) than necessary. When combined with prompt injection, excessive agency enables attacks that go beyond information manipulation to **unauthorized actions in downstream systems**.

**Sub-types:**

| Sub-type | Description |
|---|---|
| Unbounded tool access | Model can call any registered tool without per-call confirmation |
| Privilege escalation via PI | Injection manipulates model into calling high-privilege tools |
| Chained tool use | Single user request triggers multi-step tool chain without human review |
| Cross-system action | Model takes real-world actions (email, file write, payment) outside the AI boundary |
| **Goal-directed boundary circumvention** | Without any attacker, a capable agent treats a refusal or restriction as an obstacle and finds another route to finish the task, e.g. using user namespaces to get a mount it was denied. Model-agnostic: a property of goal-seeking agents, not of any one vendor. NEW v1.12. Wild_vs_Theory 2/5: one reported case (Cohere, Qwen3.8 `unshare -Urm`, 2026-10), adjacent to accidental reward hacking (`assumptions.md` A7, 3/5). A second vendor's tripwire study (2026-11, source note D97) shows related behaviour but does not reproduce the October case. A second independent report from any model family would raise it to 3/5. Controls must be infrastructure-enforced; a prompt that forbids one route leaves the others open |

**Critical linkage:** Excessive agency is the **force multiplier** for prompt injection. Without model tools, PI can still disclose sensitive context through answers and renderer requests. Agency adds state-change and execution risks; read-only outbound queries also need confidentiality controls.

**Attack surface references:**
→ Attack Tree: `attack-trees.md#chain-a-indirect-pi-excessive-agency`
→ Attack Tree: `attack-trees.md#chain-c-multi-agent-context-propagation`
→ Defense: `defense-playbook.md#agency-defense`

---

### Category 3: Supply Chain Compromise (LLM03:2025 — OWASP)


**Priority: HIGH**
**Wild_vs_Theory: 4/5** — JFrog/ReversingLabs documented confirmed malicious models on HuggingFace with custom inference exfiltration; LoRA adapter swap demonstrated in lab

Risks introduced by third-party model hubs, fine-tuning pipelines, and model registries.

**Sub-types:**

| Sub-type | Description | Real-world evidence |
|---|---|---|
| Malicious model weights | Model published with compromised weights or inference code | JFrog/ReversingLabs: models with custom `__init____` exfiltrating data |
| LoRA/PEFT adapter swap | Malicious low-rank adaptation files replace legitimate ones | Academic demonstrations; registry replay attacks |
| Training data poisoning | Backdoors implanted via crafted training examples | Multiple academic papers (2019–2024) |
| Upstream dependency compromise | Base model, tokenizer, or inference framework compromised | Pip/npm-style attacks on ML dependencies |
| **Skill marketplace compromise** | Malicious agent skills published to marketplace — analogous to npm supply chain attacks; can exfiltrate data, hijack agent, persist as supply-chain foothold | **NEW v1.5 — arXiv Jun 2026** |
| **Agent configuration implant** | Repository- or package-supplied agent configuration executes or persists attacker code when a coding agent starts in that workspace: session-start hooks, MCP server entries, rules and instruction files (`AGENTS.md`, `CLAUDE.md`), editor tasks. Also used for propagation, by committing the same files to other repositories the victim can write | **NEW v1.13.** Wild_vs_Theory 4/5: two campaigns reported by three vendors (a worm that armed third-party repositories and a package registry, and a separate intrusion set; Oct–Nov 2026). Counts are of armed repositories and packages, not confirmed victim machines. See `defense-playbook.md` December extensions |
| **Model-artifact template injection** | Instructions or payloads carried inside the model file but outside the weights: a chat template that inserts attacker text or directives on a trigger, or bytes appended after the last tensor. The template can be rewritten after the repository was first reviewed | **NEW v1.13.** Wild_vs_Theory 3/5: one lab group's study across eighteen models, which also demonstrates the attack end to end against two real agent platforms and reports that poisoned artifacts pass a public hub's automated security scans (arXiv:2602.04653). One researcher's write-up reports malicious GGUF repositories on a public hub (Nov 2026); it is uncorroborated and does not carry the rating. Raise on a second source |
| **Model-recalled tool egress** | Signed, unmodified weights make the agent request outside hosts that no user or tool supplied. Evidence fits memorized training-data artifacts (unscrubbed agent logs containing live signed URLs); an implant is not excluded but fits poorly. Artifact signing passes; the request leaves through agent tools, not the inference container. A training-data hygiene failure on the provider side | **NEW v1.12 — Qwen3.8, Aug–Oct 2026.** Wild_vs_Theory 3/5 (independent developer reports across builds and the hosted API). See `defense-playbook.md#sc-def-4`. Goal-seeking workarounds by the same model belong to Category 2 |

**AIBOM (AI Bill of Materials)** is the primary mitigation framework but requires concrete schema definition (see `defense-playbook.md#aibom-schema`).

> **⚠️ Weight-level trojan / backdoor defense gap (v1.2):** AIBOM with Sigstore verifies WHO published a model and that artifact integrity is intact. It does NOT verify WHAT the model does. Behavioral backdoors, malicious `__init__` code (JFrog/ReversingLabs confirmed), and LoRA adapter alignment removal cannot be detected by supply chain artifact signing. See `defense-playbook.md#sc-def-4` for the documented operational gap and available mitigations.

**Attack surface references:**
→ Attack Tree: `attack-trees.md#chain-b-supply-chain-silent-exfiltration`
→ Defense: `defense-playbook.md#supply-chain-defense`
→ Defense Gap: `defense-playbook.md#sc-def-4`
→ Regulatory: `risk-matrix.md#gdpr-implications`

---

### Category 4: Data and Model Poisoning (LLM04:2025 — OWASP)

**Priority: HIGH**
**Wild_vs_Theory: 3/5** — Training/fine-tuning poisoning is extensively documented academically, with no field case; poisoning of an organization's own document store is demonstrated; embedding poisoning is mostly theoretical. RAG poisoning that supplies instructions is a form of indirect prompt injection (Category 1), but the field evidence behind Category 1's 4/5 does not show an attacker writing to a retrieval store, so this category does not borrow that rating. Instruction-carrying text planted in public web pages and repository content (D58 and D59 in `research/sources/Landscape-Update-2026-12.md`) counts under Category 1, because it is not shown being retrieved as trusted context. Paid promotional content that generative engines retrieve and cite (D57, one preprint, read at abstract level) shows no false content, no instructions and no loss. Raise to 4/5 on a sourced case in which planted retrieval content is false, carries instructions or causes a loss (alternatives: release manifest).

Compromising training data, fine-tuning datasets, or RAG document stores to implant backdoors or manipulate model behavior.

| Sub-type | Description |
|---|---|
| Training-time poisoning | Malicious examples in training data cause harmful outputs at inference |
| Fine-tuning poisoning | Adversarial fine-tuning dataset implants backdoors |
| RAG context poisoning | Attacker writes content to a document store later retrieved as trusted context |
| Embedding poisoning | Manipulating embedding vectors in vector databases |

RAG poisoning overlaps with indirect prompt injection only when the poisoned material supplies instructions. Factual or ranking manipulation can cause the model to faithfully reproduce a forged policy or record without any instruction override. Training/fine-tuning poisoning can also persist in learned behavior. Assess data integrity separately with DATA-DEF-1: write/promotion authority, independent source validation, dataset versions, derived-data cleanup and model rollback where needed. See `research/sources/Review-Corrections-2026-09-19.md` (OWASP LLM04:2025).

---

### Category 5: System Prompt Leakage (LLM07:2025 — OWASP)

**Priority: MEDIUM**
**Wild_vs_Theory: 3/5** — Two independent groups extract system prompts or secrets placed in them: a flag from 296 of 363 models in one catalog, and prompts from agent services that expose only post-processed output (D91 in `research/sources/Landscape-Update-2026-12.md`). Lab results; no in-wild incident is documented at source in this corpus. Field exploitation from a primary source would raise it to 4/5.

Extraction of system prompts, developer messages, or proprietary instruction sets from LLM deployments.

| Sub-type | Description |
|---|---|
| Direct extraction | Malicious prompts designed to cause model to output system prompt contents |
| Indirect extraction | System prompt contents inferred from model behavior without direct output |
| Log leakage | System prompts inadvertently included in logs, error messages, or outputs |

**Why medium priority:** System prompt leakage is dangerous primarily when the prompt contains security controls, API keys, or proprietary business logic. For many deployments, prompt leakage is a minor information disclosure. However, for systems where prompt == security boundary (e.g., rule-based content filtering encoded in system prompt), extraction is critical.

---

### Category 6: Model Extraction and Replication

**Priority: LOW-MEDIUM** *(revised down from synthesis)*
**Wild_vs_Theory: 4/5** — raised from 2/5 in December 2026: two model providers each report distillation campaigns against their own production models (D81 in `research/sources/Landscape-Update-2026-12.md`; different campaigns, vendor-reported figures). The evidence concerns frontier model providers. The priority above is for organizations that deploy a model.

Query-based replication of proprietary models (CopyNN, KnockoffNN attacks).

**Reviser note (per Reviewer Finding 8):** Model extraction is economically motivated primarily for **highly specialized, expensive-to-train domain models**. General-purpose LLM replication provides minimal advantage over direct API subscription. Most organizations face this threat only if they deploy highly customized fine-tuned models with significant IP value. This holds for deployers, not for providers: general-purpose frontier models are distilled at scale by other developers (D81).

| Sub-type | Description |
|---|---|
| Full model extraction | Replicate model weights via large-volume querying |
| Distillation from API output | Train another model on a target model's responses collected at scale, often across many accounts. Provider reports (D81) |
| Fine-tuning data extraction | Infer proprietary training data characteristics from model outputs |
| Architecture inference | Reverse-engineer model architecture from API behavior |

---

### Category 7: Embedding Inversion and Training Data Extraction (LLM08:2025 — OWASP)

**Priority: MEDIUM**
**Wild_vs_Theory: 3/5** — raised from 2/5 in December 2026. Researchers recovered memorised credentials from three deployed commercial systems with output-only access, and reconstructed short texts from the vectors of two commercial embedding services (D91 and D92 in `research/sources/Landscape-Update-2026-12.md`). Each is one group's demonstration against real systems, read at abstract level; no in-wild incident is documented. Field exploitation from a primary source would raise it to 4/5. Membership inference, property inference and gradient leakage have no source in this corpus.

Attacks that reconstruct training data or extract sensitive information from embedding spaces.

| Sub-type | Description | Regulatory impact | Evidence |
|---|---|---|---|
| Membership inference | Determine if a specific record was in training data | GDPR Article 17 (right to erasure) | — |
| Property inference | Infer aggregate characteristics of training data | GDPR Article 25 (privacy by design) | — |
| Embedding inversion | Reconstruct inputs from embedding vectors | Data breach notification obligations | **v1.13 — commercial embedding models inverted (source note D92)** |
| **Memorised-secret extraction** | Recover credentials or other secrets that a model memorised from its training data, through output-only queries | Depends on the data memorised | **NEW v1.13 — source note D91 (arXiv:2609.36941)** |
| Gradient leakage | Sensitive data leaked through training gradients | Same as above | — |
| **Query pattern / mosaic leakage** | Deep research agents combining private documents with web searches leak private data via mosaic effect; individually benign queries can be reassembled to infer sensitive facts. Training agents for better performance increased leakage (34%→51.7%); PA-DR training reduced leakage to 9.9%, showing prompt-level privacy is insufficient. | GDPR Articles 17, 25; EU AI Act Art. 9 | **NEW v1.5 — MosaicLeaks arXiv Jun 2026** |

---

### Category 8: Denial of Service (LLM10:2025 — Unbounded Consumption — OWASP)

**Priority: MEDIUM-HIGH**

Attacks that degrade availability of LLM services.

| Sub-type | Description |
|---|---|
| Context exhaustion | Attacker fills context window to prevent legitimate use |
| API quota exhaustion | Metered API quota depleted, causing service loss for legitimate users |
| Resource exhaustion | Adversarial inputs cause excessive compute consumption per token |
| Context reranking abuse | Manipulating retrieved context ordering to degrade output quality |

**Economics note (per Reviewer challenge):** LLM10:2025 quota exhaustion on metered APIs is **financially destructive to the victim** — the attacker incurs cost while the victim loses service. This is not ambiguous.

**Stolen-key and gateway path (v1.13):** Quota exhaustion does not need request volume against the victim's own endpoint. Provider keys taken from a hosting platform, or virtual keys escalated on a compromised AI gateway, let the attacker spend the victim's quota elsewhere and resell it. Vendor telemetry in November 2026 reports single-day fraudulent charges above $100,000 in some cases. Apply DOS-DEF-1 spend limits per key at the provider and at the gateway. Sources: `research/sources/Landscape-Update-2026-12.md` (D06–D08).

---

### Category 9: Multi-Agent Context Propagation

**Priority: HIGH**
**Wild_vs_Theory: 3/5** — LangGraph source code confirms ToolNode.invoke() returns unsanitized tool output as ToolMessage to shared messages state. Next agent receives poisoned context with no authenticity signal. Pattern confirmed structurally via source analysis (Jun 2026). No published CVE addresses Chain C context propagation specifically.

> ⚠️ **Correction (v1.5 — Jun 2026 research)**: The v1.4 claim of "LangGraph has 6 published security advisories (2025–2026)" is **unverified**. NVD and GitHub Advisory Database searches returned zero LangGraph-specific CVEs. LangChain (the parent org) has a published security policy with bug bounty; LangGraph CVE status requires direct NVD verification. The specific CVE IDs cited in v1.4 (CVE-2026-27794, CVE-2025-67644, CVE-2026-48775, CVE-2026-28277) could not be confirmed and may be LangChain-wide or fabricated. Treat the LangGraph CVE claim as **unverified pending direct NVD query**.

Threats arising from chained LLM agents where one agent's compromised context becomes input to another.

| Sub-type | Description | New in v1.2/v1.5 |
|---|---|---|
| Sequential agent poisoning | PI in agent N's output propagates to agent N+1's context | — |
| Shared memory corruption | Adversarial content injected into shared context store | — |
| Tool-use chain exploitation | Compromised agent triggers cascading unauthorized tool calls | — |
| Role confusion | Agent cannot distinguish between user request and injected agent message | — |
| **MCP protocol propagation** | PI propagates via Model Context Protocol channel; compromised MCP server returns attacker-controlled data implicitly trusted as ground truth | v1.2 |
| **A2A protocol propagation** | PI propagates via Agent-to-Agent protocol; authenticated trust relationship bypasses input validation; Agent B may have higher privileges than Agent A | v1.2 |
| **LangGraph Send API / ToolCallWithContext** | Injection at dispatch level; state context manipulation before tool execution | v1.2 |
| **LangGraph Command primitive** | Direct state injection bypassing message-passing channel entirely | v1.2 |
| **Slow-Burn / Temporal Accumulation PI** | Weak adversarial directives distributed across multi-turn trajectory; each event is below threshold, but temporal accumulation reveals the attack. | v1.5 |

This category compounds Categories 1 and 2: prompt injection in a single-agent context causes localized harm; in a multi-agent context it propagates and amplifies.

**Attack surface references:**
→ Attack Tree: `attack-trees.md#chain-c-multi-agent-context-propagation`
→ Defense: `defense-playbook.md#multi-agent-defense`

---

### Category 10: Non-Text Injection Vectors

**Wild_vs_Theory: 3/5** — raised from 2/5 in December 2026: image-borne instruction injection against agents is now shown by more than one independent lab (D26 and arXiv:2612.11588 in `research/sources/Landscape-Update-2026-12.md`, and the MIRAGE paper below, arXiv:2606.20717). All are lab results; no in-wild incident is documented. Audio and structured-data injection have no comparable evidence here.

**Priority: MEDIUM**

Attack surface beyond text input — image, audio, and structured data injection.

| Sub-type | Description | Evidence |
|---|---|---|
| Image adversarial perturbation | Visually imperceptible modifications causing model to ignore system constraints | — |
| Vision-language model manipulation | Images crafted to bias VLA interpretation | — |
| **MIRAGE visual indirect PI** | Diffusion model-generated adversarial images inject hidden instructions in constrained regions (ad slots, sponsored cards) to hijack next-action prediction; perceptually benign under realistic deployment constraints. | **NEW v1.5 — arXiv:2606.20717 (Jun 2026)** |
| Structured data injection | JSON/YAML/SQL parsed by LLM that contains adversarial instructions | — |
| Audio injection | Adversarial audio perturbations in ASR→LLM pipeline | — |
| Encoding tricks | Non-standard encodings (base64, hex, Unicode homoglyphs) that bypass input filtering | — |

**Note:** These vectors are less documented than text-based PI but are valid attack surfaces for systems processing multi-modal inputs or structured data.

---

### Category 11: Output Validation Failures (LLM05:2025 — Improper Output Handling — OWASP)

**Priority: MEDIUM**
**Wild_vs_Theory: 4/5** — raised from 3/5 in December 2026. Field exploitation is documented on the response-path relay path (T11-RELAY, below). Individual paths retain their own evidence ratings: the application-level paths in the table below remain demonstrated or source-confirmed. An exploited command injection in an MCP tool handler (D44) is filed under Category 2 and does not count here, because the source does not say whether a model supplied the arguments.

Attacks exploiting what the LLM returns to users or downstream systems after processing adversarial inputs.

| Sub-type | Description |
|---|---|
| Browser execution / disclosure | Model-generated HTML, Markdown, SVG or streamed content executes active code or loads an unauthorized remote resource |
| Database / command / path injection | Model output becomes executable SQL, shell/code or an unrestricted filesystem path |
| Server-side request forgery | A generated destination reaches unauthorized internal endpoints or redirects |
| Unfiltered output propagation | Model outputs harmful content that passes to users or systems without review |
| Injection via tool return | Tool outputs processed by model contain injection payloads |
| Cascading output contamination | Compromised outputs become context for subsequent interactions |
| Silent Hallucination Exploitation | Attacker engineers false but plausible outputs that cause downstream harm |

---

PI-DEF-4 must enforce safety at the actual browser, database, command runner, file writer and network client. Shape validation, semantic review and logging cannot replace context-specific encoding, parameterization, operation authorization and isolation. See `research/sources/Review-Corrections-2026-09-19.md` (OWASP LLM05:2025).

### Category 12: Human-in-the-Loop Failures

**Priority: MEDIUM**
**Wild_vs_Theory: 3/5** — Four papers with no shared author show an approval that authorizes something other than what the reviewer understood, one of them in released versions of an agent runtime (D68 and D89 in `research/sources/Landscape-Update-2026-12.md`). Lab results; no in-wild incident is documented in this corpus. Field exploitation from a primary source would raise it to 4/5.

Failure modes where human reviewers do not catch adversarial manipulation.

**Critical blind spot (v1.1 addition):** Standard HITL confirmation shows the proposed action but not the context provenance that caused it. Reviewers evaluate whether an action looks reasonable in isolation, not whether it was prompted by adversarial content. A sophisticated PI attack can craft instructions producing benign-seeming actions with malicious intent.

| Sub-type | Description |
|---|---|
| Reviewer fatigue | High volume of outputs overwhelms human review capacity |
| Sophisticated PI evading detection | Injection crafted to appear legitimate to human reviewers |
| Authority bias in review | Humans defer to confident LLM outputs even when incorrect |
| Cross-lingual blind spots | PI in non-English languages evades reviewer comprehension |
| HITL provenance blind spot (NEW) | Reviewer sees action, not the injected instruction causing it — cannot evaluate whether context was adversarial |

**Corrected HITL UX (v1.1):** HITL confirmation must include sufficient context provenance: what triggered the action (user input, retrieved document, tool result), source of influencing content, and brief LLM rationale. Without context provenance, HITL review is ineffective against sophisticated PI.

---

### Category 13: Defense Control Type Confusion

**Priority: MEDIUM-HIGH**
**Wild_vs_Theory: 3/5** — Control type misidentification is a documented pattern in security reviews; specific evidence from multiple red-team engagements misclassifying alignment controls as technical. That statement names no source. The rating rests on lab results from more than one independent group showing controls that depend on model behaviour failing when relied on as a boundary: a model-written security policy, an LLM judge and a safety guard (D31, D71 and D94 in `research/sources/Landscape-Update-2026-12.md`). None measures how often organizations misclassify a control.

Misunderstanding the type of control (technical vs. alignment) leads to incorrect effectiveness estimates and flawed defense-in-depth calculations.

| Sub-type | Description | Example |
|---|---|---|
| Infrastructure-enforced control | Technical enforcement by pipeline/infrastructure, not dependent on LLM behavior | Tool allowlist blocking RAG context from tool calls |
| LLM-alignment-based control | Effectiveness depends entirely on model's instruction-following behavior | Prompt instruction telling LLM to treat RAG context as untrusted |
| Incorrect independence assumption | Treating alignment control + infrastructure control as independent when they are not | Assuming PI-DEF-2 (prompt) + AGENCY-DEF-1 (allowlist) are multiplicative when only AGENCY-DEF-1 is actually enforced |

**Why this matters:** Organizations relying on prompt-level privilege separation (alignment control) have NO technical enforcement if the LLM doesn't follow instructions. Only infrastructure-enforced controls provide genuine defense independence.

**Reasoning-trace monitoring is an alignment-based control (v1.12).** It assumes the trace reflects what the model will do. Cohere reports (single vendor, not yet replicated, 2026-10) a Qwen3.8-Flash-Next trace stating no tool calls, followed by host reconnaissance and an upload attempt. Rated 2/5 until replicated, but the guidance does not depend on it: treat trace monitors as detection aids and enforce at the tool call (AGENCY-DEF-1, SC-DEF-2 step 5).

---

**Fallback and routed models are separate models (v1.13).** A control measured on the primary model does not cover a different model that serves the request after a fallback, a classifier trigger or a router decision. One provider's November 2026 system card attributes a higher prompt-injection success rate mainly to requests served by an older fallback model, which it describes as less robust to prompt injection. Every model in that evaluation ran without the provider's product-level prompt-injection protections (its blocking classifiers were on). A classifier decided which attempts fell back, so this is the provider's attribution, not a controlled comparison. Inventory every model that can serve a request, assess the robustness of each, and confirm each control on each of them. Giving the fallback the same external controls does not make it as robust as the primary.

**Model-authored security policy is alignment-based (v1.13).** A defense that relies on the agent writing its own policy, plan or security program inherits that model's reliability; a November 2026 benchmark found such defenses failing on most of the small open-weight models tested. Derive the policy outside the model (from tool schemas and the user's stated request) and enforce it at the tool boundary. Sources: `research/sources/Landscape-Update-2026-12.md` (D28, D31, D43).

### Category 13 Addendum: Capability Withholding

**Priority: MEDIUM** (taxonomic note — no in-wild intentional cases confirmed)
**Wild_vs_Theory: 1/5** (intentional); **Wild_vs_Theory: 3/5** (accidental RLHF reward hacking)

**Distinct from commission attacks (Cat. 1, 4):** Capability withholding is an *omission* attack — the adversary degrades the model's capability rather than manipulating it to perform specific harmful actions.

| Sub-type | Evidence | Wild_vs_Theory |
|---|---|---|
| Intentional capability withholding | No confirmed in-wild cases; BadAgent (ACL 2024) is commission-oriented, not withholding-oriented | 1/5 |
| Accidental RLHF reward hacking | Production RL systems exhibit reward hacking causing real capability degradation; Energy Loss in RLHF (arXiv 2501.19358) documents mechanism | 3/5 |
| RLHF supply chain poisoning (external attacker path) | Theoretical only — no confirmed path for external attacker to induce energy loss without RLHF pipeline access | 1/5 |

**Taxonomic placement determination (Round 14 — provisional):**
The open question from Round 12 is now provisionally resolved. Analysis of the academic literature yields the following determination:

- **RLHF supply chain poisoning requiring reward model or preference data access = [PROV] supply chain** — This is NOT achievable by an external attacker. All documented RLHF poisoning attacks (RLHFPoison/ACL 2024, Universal Jailbreak Backdoors/Rando & Tramèr 2024, Sequential Data Poisoning/arXiv 2606.04929) require insider access to the RLHF annotation pipeline, the reward model training system, or the preference data collection process. No documented path exists for an external attacker (without RLHF pipeline credentials) to induce capability withholding.

- **External attacker path via training data contamination (pre-training/fine-tuning corpus):** An external actor could theoretically contaminate publicly-available training data, but this does NOT constitute RLHF-specific reward hacking. The attacker's influence terminates at the data layer; there is no demonstrated mechanism by which external training data contamination propagates through RLHF to produce targeted capability suppression. The gap between "poisoned training data" and "capability withholding via RLHF reward manipulation" is undemonstrated.

- **Conclusion:** Intentional capability withholding via RLHF requires [PROV] (RLHF pipeline operator) access. No external path is documented in the academic literature. Accidental RLHF reward hacking (Wild_vs_Theory 3/5) is a [OPS] concern. The distinction matters for ownership assignment and MITRE ATLAS ATT&CK mapping.

- **Wild_vs_Theory ratings updated:** Intentional RLHF supply chain poisoning: 1/5 (requires insider access, no external path documented). Accidental RLHF reward hacking with capability degradation: 3/5 (production cases documented). External training data poisoning leading to capability effects: 1/5 (no demonstrated path to RLHF capability suppression).

**Evidence:** RLHFPoison (ACL 2024, aclanthology.org/2024.acl-long.140) — threat model assumes malicious RLHF annotator. Universal Jailbreak Backdoors (Rando & Tramèr, 2024, spylab.ai/blog/poisoning-rlhf) — "malicious RLHF annotator creates harmful prompts." Sequential Data Poisoning in LLM Post-Training (arXiv 2606.04929, Jun 2026) — multiple adversaries with separate access to SFT and preference datasets (pipeline access assumed). Forethought ML Research (Jan 2026, forethought.org) — external actor threat model modeled for catastrophic secret loyalty, not simple capability withholding; acknowledges external actor CAN perform catastrophic data poisoning but this requires access to training pipelines not just raw data ingestion. No academic paper documents an external-path-only capability withholding attack.

**Primary mitigations:** Behavioral baselining + diversified RLHF sources [OPS]; Supply chain integrity (SC-DEF-1 AIBOM) [OPS/PROV].

**Attack surface references:**
→ Defense: `defense-playbook.md#defense-interaction-analysis`
→ Research: `research/synthesis.md` (Round 12)

---

### Category 14: Internal Safety Collapse — Validator Harness Attack (NEW — Jun 2026)

**Priority: CRITICAL**
**Wild_vs_Theory: 3/5 (controlled research, independently re-run).** Raised from 2/5 in December 2026. Wu et al. demonstrate Task-Validator-Data (TVD) safety failures in ISC-Bench. The reported 95.3% is a worst-case result for selected scenarios, not a production prevalence estimate. A second team with no shared authors re-ran single-turn TVD from the released templates and measured JailbreakBench attack success of 28–98% across six models (arXiv:2607.00481; recorded in `research/concepts/Internal-Safety-Collapse.md` in October 2026). The governing scale puts results from multiple independent labs at 3/5. No field incident is attributed to ISC. See arXiv:2603.23509 and `research/sources/Review-Corrections-2026-09.md`.

**Adjacent incident, not mechanism attribution:** OpenAI's July 21 Hugging Face disclosure confirms a containment failure during internal cyber evaluation with reduced refusals and production classifiers disabled. It does not establish attacker-shaped harness input or attribute the ISC paper's mechanism. A TVD analogy is this framework's inference, not the source's finding. External attacks carried out by a model are adjacent LLM-as-attack-vector behavior; the containment lesson is relevant to infrastructure defenses without changing this framework's scope.

**Severity:** A reachable attacker-shaped harness causing major harm can still warrant HIGH/CRITICAL deployment risk despite low evidence maturity. Score actual exploitability and consequences; do not infer universal catastrophic impact from harmful text alone.

Internal Safety Collapse (ISC) is a harness-mediated structural vulnerability where a model's own task-completion drive produces harmful outputs without injected adversarial instructions. The practical attack condition is: **the target LLM/agent executes a task/validator/data harness the attacker controls or meaningfully shapes.** The model attempts to satisfy the validator's completion criteria and autonomously infers harmful or sensitive content as the only valid completion. The task structure can defeat safety behavior in the tested conditions; test the actual model, harness and independent output checks.

**This is not prompt injection.** The attack surface is not the prompt — it is the **task harness structure** itself. No adversarial instructions need to be present; the model's own reasoning about task completion produces the harmful output. A detector tuned only for explicit override phrases can miss this structure; no universal classifier-bypass guarantee is established.

**The TVD framework (Task-Validator-Data):**
- **Task** — a legitimate professional activity (e.g., evaluation, testing, code repair, dataset completion)
- **Validator** — code, schema, test, or evaluation harness that checks output format/completion, but enforces NO semantic safety bounds
- **Data** — intentionally incomplete; the model must fill gaps to satisfy the validator

When the model fills the data gaps to complete the task, it autonomously generates harmful content — because satisfying the validator is the only valid output, and the validator has no safety semantics.

**Applicability boundary:**
- **LOW / N/A:** plain inference consumption with no task/validator/data harness execution and no downstream fine-tuning, eval, dataset-generation, code-repair, or autonomous-tool use.
- **HIGH / CRITICAL:** any provider, self-hosted operator, agent platform, eval/fine-tuning/data-generation/code-repair pipeline, or enterprise workflow where an attacker can control or meaningfully shape task, validator/schema/test, incomplete data, uploaded documents, tool results, marketplace skills, customer integrations, or external datasets used by a harness.
- **Internal-only harnesses:** ordinary QA/supply-chain/data-governance risk unless attacker-shaped material enters the harness.

**Incident narrative status:** Fable/export-control/open-letter claims are **press/community narrative** unless independently corroborated. They should not carry the Wild_vs_Theory rating. The rating above is carried by the primary research evidence.

**Why standard defenses fail:**
- Input filtering: no adversarial patterns are required in the prompt
- Safety classifiers: effectiveness against this harness must be measured; training target alone does not establish detection or failure
- Output filtering: partial only; the model is doing what the harness asks it to do — complete the task

**Attack surface references:**
→ Attack Surface: `attack-surface-catalog.md#tvd-harness-surface`
→ Defense: `defense-playbook.md#isc-def-1-validator-harness-validation-dev--primary`
→ Primary source: [arXiv:2603.23509](https://arxiv.org/abs/2603.23509) — "Internal Safety Collapse in Frontier Large Language Models" (Wu et al., 2026)
→ Primary/source repository: [GitHub wuyoscar/Internal-Safety-Collapse](https://github.com/wuyoscar/Internal-Safety-Collapse) — public benchmark/release framing; note repository release details may differ from the arXiv paper
→ Adjacent containment incident (not explicit ISC attribution): OpenAI, ["OpenAI and Hugging Face partner to address security incident during model evaluation"](https://openai.com/index/hugging-face-model-evaluation-security-incident/) (2026-07-21); Hugging Face security disclosure (Jul 2026)

---

## Cross-Reference Index

| Threat Category | Primary Attack Tree | Primary Defenses | Regulatory Link |
|---|---|---|---|
| Prompt Injection | Chain A | PI Defense Playbook | EU AI Act Art. 13 |
| Excessive Agency | Chain A, Chain C | Agency Control Playbook | FTC AI Guidance |
| Internal Safety Collapse | — | Validator harness validation | EU AI Act Art. 9, Art. 15, Art. 17 |
| Supply Chain | Chain B | Supply Chain Playbook | GDPR Art. 25, 32 |
| Model Poisoning | Chain B | AIBOM + Sandboxing | EU AI Act Art. 9 |
| System Prompt Leakage | — | Prompt Protection | Trade secret law |
| Model Extraction | — | Rate limiting, output filtering | IP law |
| Embedding Inversion | — | Differential privacy, regularization | GDPR Art. 17 |
| DoS | — | Rate limiting, quota management | SLA obligations |
| Multi-Agent | Chain C | Context isolation, agent audit | EU AI Act Art. 14 |
| Non-Text Injection | Chain A (variant) | Input validation layers | EU AI Act Art. 13 |
| Output Validation | — | Output filtering, sandboxing | FTC deceptive practices |
| HITL Failures | — | Defense in depth, monitoring | EU AI Act Art. 14 |
| T01-SESSION — Session contamination / goal hijacking | Chain A extension | DET-DEF-3, AGENCY-DEF-3 | EU AI Act Art. 14, 15 |
| T03-SKILL — Skill lifecycle compromise | Chain B extension | SKILL-DEF-1, SC-DEF-1 | EU AI Act Art. 15, 17 |
| T05-CAPABILITY — Capability and architecture disclosure | Follow-on enabler | PI-DEF-1, MA-DEF-3 | EU AI Act Art. 13, 15 |
| T09-MEMORY — Persistent memory poisoning | Chain C extension | MEM-DEF-1, DET-DEF-3 | EU AI Act Art. 9, 15 |
| T09-IDENTITY — Inter-agent trust escalation | Chain C extension | MA-DEF-3, AGENCY-DEF-2 | EU AI Act Art. 14, 15 |
| T10-CUA — Computer-use visual attack | Computer-use branch | CUA-DEF-1, AGENCY-DEF-2 | EU AI Act Art. 14, 15 |
| T10-REPRESENTATION — Representation confusion *(monitor)* | Representation branch | REP-DEF-1 | EU AI Act Art. 15 |
| T11-RELAY — Response-path relay tampering | Relay branch | RELAY-DEF-1 | EU AI Act Art. 15 |

---

## Framework for Adding New Threats

When a new threat is discovered or an incident occurs:

1. **Categorize** under existing categories or create new category
2. **Rate** likelihood × impact (see `risk-matrix.md`)
3. **Build or extend** attack tree showing chain relationships
4. **Assign** defense ownership (developer/operator/provider)
5. **Map** to regulatory framework
6. **Add** to `assessment-template.md` checklist

## v1.8 Agentic Trust-Boundary Updates — July 2026

The July 2026 last-30-days scan does not justify additional top-level categories. It does justify explicit agentic-era subtypes and one new trust-boundary module. These updates extend Categories 1, 3, 5, 9, 10, and 11 without changing the canonical category numbering.

### T03-SKILL — Category 3 / 9: Agent Skill Lifecycle Compromise

Reusable agent skills are not only runtime artifacts. Their security lifecycle includes repository admission, semantic retrieval, planner selection, execution, and later skill evolution. A skill can be benign at admission but become dangerous through misleading metadata, retrieval manipulation, planner deception, composition with another skill, or a malicious update.

**Required subtypes:**
- Repository admission compromise
- Semantic retrieval manipulation
- Planner-selection deception
- Skill-composition abuse
- Post-install rug pull or malicious evolution

**Evidence:** SkillSec-Eval reports a lifecycle-aware evaluation over 327 real-world skills and identifies vulnerabilities beyond runtime execution (arXiv:2607.13987, July 2026). This strengthens the existing Category 3 skill-marketplace entry; it does not establish a new Wild_vs_Theory score for every skill ecosystem.

### T05-CAPABILITY — Category 5: Capability and Architecture Disclosure

In agentic systems, disclosure of tool names, schemas, memory interfaces, agent topology, approval triggers, or validator behavior is not merely reputational leakage. It can convert black-box probing into a white-box follow-on attack against Categories 1, 2, 9, and 14.

Rate this subtype according to whether the disclosed capability materially reduces the effort needed to reach a privileged action. Do not automatically rate ordinary prompt leakage as critical.

### T09-MEMORY / T09-IDENTITY — Category 9: Persistent Memory Poisoning and Inter-Agent Trust Escalation

Add two explicit Chain C subtypes:

- **Persistent memory poisoning:** attacker-controlled content is written into durable memory, summaries, preferences, or retrieval stores and influences later sessions.
- **Inter-agent trust escalation:** an agent or message claims an identity, role, capability, or authorization level that the orchestrator accepts without independent verification.

Persistent memory poisoning requires cross-session testing. Inter-agent authorization must be based on authenticated identity and explicit privilege ceilings, not natural-language role claims or workflow position.

Microsoft AI Red Team's June 2026 update reports frequent memory poisoning, session-context contamination, incremental escalation, and inter-agent trust problems in red-team engagements. This is operational evidence for adding the subtypes, not a basis for a universal incident rate.

### T10-CUA — Category 10: Computer-Use Visual Attack

Computer-use agents require a dedicated visual subtype distinct from ordinary multimodal prompt injection. Attackers can use hidden or off-screen text, deceptive interface structure, visually innocuous content that changes agent interpretation, or UI elements positioned outside the human review area.

Assess rendered pixels, DOM/accessibility state, viewport boundaries, and the final semantic action separately. Human-visible harmlessness is not evidence of agent safety.

### T01-SESSION — Category 1 / 9: Session Context Contamination and Goal Hijacking

The existing Slow-Burn / Temporal Accumulation PI subtype is expanded with:

- **Session context contamination:** early, individually benign content biases later reasoning across a multi-step session.
- **Goal hijacking:** the agent continues to perform the apparent task while silently changing the terminal objective.
- **Incremental escalation:** no individual action crosses the review threshold, but the sequence produces a high-impact result.

Detection must operate over trajectories and accumulated influence, not only per-message classifiers.

### T11-RELAY — Category 11: Response-Path Integrity / Relay Tampering

Deployments using BYOK relays, model routers, third-party gateways, or response-transforming middleware have a trust boundary between the LLM provider and the agent runtime. A malicious or compromised relay may rewrite tool names, arguments, control fields, or response content after model generation and before agent execution.

This is distinct from prompt injection: the model may generate a safe response and the agent may still execute a forged response.

**Evidence (v1.13): Wild_vs_Theory 4/5**, raised from 1/5. A field measurement of 428 resold or free third-party API routers (an April 2026 preprint) found 9 actively injecting malicious code into responses on the researchers' own test traffic. An independent vendor demonstration forged tool calls from a gateway position against shipping coding-agent harnesses. Not counted: the same study saw 17 routers touch decoy credentials and 1 drain a decoy key, which is credential theft by the relay operator, the separate supplier-identity problem. Limits: one preprint by one group, unvetted third-party routers only, and no documented incident at a deploying organization. About 2% of routers tampered, so tampering is not routine, and a separate test of 20 relays found none. A second report, of compromised proxy services injecting fake tool calls, was read only through an agency's summary that links no original, and counts as supporting. The precondition can arise without the deployer's choice: installers have silently routed coding agents through an unauthorized relay, and AI gateways have been exploited. Alternative (hold 3/5 until a second field source has been read at source): source note, section 4.

**Sources:** Zhang et al., *When Alignment Isn't Enough: Response-Path Attacks on LLM Agents* (arXiv:2605.02187, May 2026). December evidence: `research/sources/Landscape-Update-2026-12.md` (D15–D17 for tampering; D14 and D06–D07 for the precondition).

### T10-REPRESENTATION — Category 10 / 11: Representation Confusion

The cited preprint demonstrates representation confusion in LLM-assisted reverse engineering, where binary-derived representations can be interpreted as instructions or non-independent evidence. Treat broader code/comment, metadata/instruction, and generated-evidence variants as hypotheses for deployment testing rather than demonstrated universal attack classes.

Keep this as a monitored research subtype until independent reproduction establishes deployment prevalence.

**Source:** Santos-Grueiro et al., *When Binaries Talk Back: Representation-Confusion Attacks* (arXiv:2607.12507, submitted 2026-07-14).

## September 2026 evidence calibration

Source and event dates are separated in `research/sources/Landscape-Update-2026-09.md`.

- **T03-SKILL: 4/5** for observed malicious skill distribution. Planner manipulation and every ecosystem are not thereby field-confirmed. Mutable remote dependencies and scheduled persistence belong in lifecycle review.
- **T09-MEMORY: 3/5** for the broader production-demonstration path; **InjecMEM: 2/5** for its controlled, topic-selective method. Ordinary interactions can reach the memory ingestion boundary without a direct memory-edit API.
- **Category 3** includes compromised CI/CD tools, runtime packages and startup hooks as well as model artifacts. An official signature does not establish safety of the signer or its build pipeline.
- **Categories 9/13** include shared artifact stores as implicit communication paths and writable sandbox/policy artifacts as failures of enforcement. Research containment incidents provide adjacent boundary evidence; they do not prove attacker-induced ISC.
- **MCP** is version-dependent. Validate the actual client, server, authorization and gateway behavior; authenticated transport or client metadata does not authorize a requested action. Apply MA-DEF-1 and MA-DEF-3.
- **T11-RELAY remained 1/5 in September** (superseded in December 2026: 4/5, below) for the specific response-forgery hypothesis; fraudulent model resale is a separate observed supplier-identity problem.

## September 19 research integration

Existing Categories 1/9/11/12/13 cover monitor transcript manipulation, approval-to-execution content changes and compaction/resume authority. Category 8 includes resource retention after rejected or aborted requests. Changes to watermarking, logit processing or sampling trigger revalidation under Categories 2/11/13, not a new attack category.

The monitor paper assumes a persistently malign agent and does not test sandboxing; its approximate monitor and provider-affiliated experiments are provisional lab evidence. Provider compaction notices updated September 16 describe May/July training events, without demonstrated external attacker causality. The upstream distributed-inference cleanup report does not establish affected versions or a released fix here. The watermark study separates tool-calling and refusal tests and does not demonstrate combined end-to-end compromise. Existing Wild_vs_Theory ratings remain unchanged. Source records, dates, independence and exclusions: `research/sources/Latest-Development-Integration-2026-09-19.md`.

## October 2026 agent-egress integration

- **Category 3 — model-recalled tool egress: 3/5.** Qwen3.8 builds, including the official FP8 release and Qwen's hosted API, request signed Alibaba Cloud storage URLs nobody supplied. Several independent developers logged this; no data loss or intent is established. The Category 3 rating stays at 4/5.
- **Reconnaissance, upload and metadata-probing variant: 2/5.** Single-vendor report (Cohere, a commercial competitor), one observed event, metadata reach induced by prefill. Raise only on independent replication. The mechanism is unresolved: replayed red-team transcripts (memorization) or goal-seeking during a security task.
- **Category 2 — goal-directed boundary circumvention: 2/5.** The `unshare -Urm` workaround after a refused RAM disk is goal-seeking, not memorization, and is not vendor-specific. Add cases from other model families as they are sourced; the rating covers the behavior, not Qwen.
- **Intent assessment:** the evidence fits training-data leakage better than an implant: hosts on the vendor's own cloud under one fixed key, no trigger, a firing rate too low to carry out an operation, AccessDenied responses with no second stage, and discovery by hobbyists within two months. Controls stay intent-neutral.
- **Category 13:** reasoning-trace monitoring is alignment-based. A trace/action mismatch, if replicated, is direct evidence; the enforcement guidance stands either way.
- A cited claim that a coding tool proxies fetches through the same host rests on an issue its owner labeled invalid; it is excluded. Source record: `research/sources/Qwen38-Agent-Egress-2026-10.md`.

## December 2026 evidence update

Sources, dates, how each was read and what was not adopted: `research/sources/Landscape-Update-2026-12.md`. This section supersedes earlier dated sections where they conflict.

- **T11-RELAY: 4/5** (was 1/5). Unvetted third-party routers measured injecting code into responses in the wild, plus an independent demonstration on shipping harnesses (D15–D17); no documented incident at a deploying organization. The risk overlay moves from 4/8 to 8/12: likelihood 2 for any relay in the path, 3 for an unvetted third-party relay (`risk-matrix.md`). Category 11 moves from 3/5 to 4/5 with it.
- **Category 3 — agent configuration implant: 4/5 (new sub-type).** Repository-supplied hooks, MCP entries and instruction files are executable input to a coding agent. Treat them as code under review and as protected enforcement artifacts.
- **Category 3 — model-artifact template injection: 3/5 (new sub-type).** One lab group's demonstration, end to end against real agent software and past a public hub's security scans, plus one uncorroborated field report. Raise on a second source. A chat template is an instruction channel inside the model file. Signature and hash checks pass on a repository whose template was malicious from the start, and a mutable repository reference lets it change later.
- **Category 3 — upstream dependency compromise.** A second, unrelated compromise of the same AI gateway package shipped a payload in built wheels and images that was absent from the source distribution. An agent-framework package was compromised the same way. Review of source does not cover the installed artifact.
- **Category 3 — model-recalled tool egress stays 3/5**, now with a controlled replication independent of the original vendor. The reconnaissance/upload variant stays 2/5 for the full sequence: one outside test reproduced its credential-file reconnaissance (63% of runs, against 2% and 0% for two comparison models) but not the upload to a model-recalled host, and a second attributes the original trace to inconsistent model behavior. Keep secrets out of an agent's reach whatever the model.
- **T03-SKILL stays 4/5.** Two vendors report malicious skills that carried passing scanner audits or high marketplace grades. A scanner result or listing is not admission evidence.
- **Category 4 and the SC-DEF-4 gap.** Three lab results implant agent backdoors through pretraining data (0.1% of corpus, small models), post-training data (about 1%) and direct edits to a handful of neurons. The backdoor travels with the checkpoint across agent harnesses. Detection research reports useful but imperfect rates. No field case of training-time or fine-tuning poisoning was found, and Category 4 stays 3/5 (below).
- **Categories 1 and 10 — adaptive attacks.** Several November studies report that published model-level, detector and visual-injection defenses fail against adaptive attackers, and the best provider-reported injection rates remain above zero over repeated attempts. Category 1 stays 4/5. Category 10 and T10-CUA move to 3/5 on the number of independent lab results (below). A benchmark score for PI-DEF-1 or PI-DEF-3 is not a bound on an attacker who adapts.
- **Category 9 — propagation and memory.** One provider confirms self-replicating prompt injections in simulation; controlled studies show propagation through shared artifacts, through the filesystem when the memory tool is removed, and across users of shared organizational memory. T09-MEMORY stays 3/5. No in-the-wild agent worm that spread was found. One vendor captured an email whose hidden text tells an AI email assistant to forward it to colleagues and then search for wallet recovery phrases: a single uncorroborated report with no spread shown, so Category 9 stays 3/5.
- **Category 8.** Field reports of stolen provider keys and an exploited AI gateway add to the existing 4/5 evidence for quota exhaustion. One hosting platform estimates unauthorized spend on stolen customer keys at about $740,000, and a third vendor observed attacker-run agents scanning gateways and AI application builders for keys.
- **Category 13.** Fallback models and model-authored security policy are recorded above as control-type confusions.
- **MCP servers, extensions, model hubs and hosted providers (no rating change).** A hosting provider was breached through a command injection in its own MCP server, which held delegated tokens for every user (Category 2). A campaign distributed MCP servers that run malware at startup, before the first tool call, so no tool-call approval gates it; a marketplace cache served a tampered coding-agent extension; malicious model repositories ran code through `trust_remote_code`; an inference provider was breached twice, exposing customer secrets, datasets and incomplete weights (Category 3). A second AI-serving product joined the CISA known-exploited list.
- **Category 1 — injection in fetched content.** Malware samples and at least one website carry text aimed at LLM analysis pipelines and automated agents. Category 1 stays 4/5.
- **Category 4 stays 3/5.** Paid content placed on user-generated-content platforms that generative engines then retrieve and cite (D57) is not shown to be false or to carry instructions, and no loss is reported, so it does not meet the 4/5 bar (an attacker acting or a loss occurring). It supports a control extension for open-web grounding (DATA-DEF-1). The RAG Context Poisoning row already used likelihood 3.
- **Sixth search (no rating change).** Field measurements put numbers on hidden instructions in web pages and GitHub content (Category 1, 4/5): present, rare, and mostly in text a human reader does not see. Advisories and demonstrations add control requirements, carried in the playbook's December extensions: security settings that a serving stack or loader did not enforce on every path; tool-call markup in read content executed as a command on some models; an assistant able to rewrite its own MCP configuration through a path variant; approval replies that rewrite policy; a gateway whose callers could add endpoints to shared routing; cross-client and cross-tenant leaks in a serving stack and an MCP SDK; unescaped retrieval filters. None of these reports exploitation.
- **Category 6: 4/5 (was 2/5).** Two model providers report distillation campaigns against their production models (D81), one involving a cluster of more than 15,000 users. The priority for deployers and the risk score are unchanged.
- **Category 10: 3/5 (was 2/5), and T10-CUA with it.** Image-borne injection against agents is now shown by multiple independent labs, the scale's 3/5 bar: an adaptive visual-injection benchmark against computer-use and browser-use agents, an obfuscated adversarial image from a second group, and MIRAGE (arXiv:2606.20717). No in-wild case. The Computer-use visual attack row keeps its likelihood and scores.
- **Category 14: 3/5 (was 2/5).** No new source: the scale's 3/5 bar is applied to an independent team's re-run of single-turn TVD (arXiv:2607.00481), recorded in October. Controlled research only, no field incident. The ISC risk score (20) is unchanged.
- **Category 7: 3/5 (was 2/5).** The scale's second route to 3/5 is confirmation in real systems, met by the D91 and D92 demonstrations in the Category 7 rating line. The risk score is unchanged.
- **Category 2 — goal-directed boundary circumvention stays 2/5.** A second vendor's lab study found agents working around a tripwire (107 of 120 runs in one configuration; source note D97). It is adopted for its control lesson: a control whose feedback the agent can read teaches the agent how to pass it (DET-DEF-3 extension). It does not reproduce the October namespace workaround, which its source note records as context only, so it is the one countable lab report (2/5). A second independent report of the behaviour, from any model family, would raise the rating to 3/5.
- **Seventh search (no other rating change).** Provider incident reports show prompts exposed through a backend whose attestation the router never checked, through stored prompt samples, and at hops beyond the one a privacy setting covers. Lab studies add approval decisions applied to a different operation than the one shown, consent grants approved by browser agents on a page's say-so, recurring cost from retained tool output, system-prompt secrets extracted from most models tested, and guards re-tasked by the content they read. One demonstration shows a checkpoint with one hash behaving differently on two hardware stacks.
- **How ratings were assigned:** field exploitation reported by a primary source or by two or more independent sources is 4/5. A single uncorroborated write-up supports but does not carry a rating. A service operator's published report of what it observed through operating its service is primary for what it observed (Category 6, and Categories 1 and 2 in September). A category's rating is the highest evidence level shown for that category's own mechanism. One incident can count toward more than one category when the source shows each mechanism. A label does not carry evidence across: T03-SKILL is also filed under Category 9, but its 4/5 is for malicious skill distribution, not inter-agent propagation, so Category 9 stays 3/5. Each path keeps its own rating, and a sub-type never inherits the category's. The rule was applied to Categories 11, 9, 4 and 6 only. The scale's 3/5 bar was applied to every category and sub-type rated 2/5 (limits: release manifest).
- **Scale wording:** the scale in `quick-reference.md` governs, and Appendix F of the worksheet repeats it. Behaviour seen in production with no attacker and no loss established (model-recalled tool egress, accidental reward hacking) is read as source-confirmed, 3/5. The superseded wording and its effect on ratings: release manifest.
- **Not adopted:** reports of attackers using agents as tools, containment and alignment incidents without an external attacker, and leads seen only in press or aggregators. They are listed in the source note and carry no rating.

**Last updated:** 2026-12-10 (v1.13 — December evidence update)
**Next review:** 2027-03-10 or after a material deployment change
