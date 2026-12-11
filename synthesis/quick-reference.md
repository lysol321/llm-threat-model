# LLM Threat Modeling — Quick Reference

**Version:** 1.12 (December evidence update)
**For:** Engineering teams (no ML security expertise required for the assessment session; some follow-up deployment tests need a specialist)
**Time to complete assessment:** Under 4 hours (design target; not a measured time)
**Date:** 2026-12-10

---

## 14 Threat Categories at a Glance

| # | Threat | One-Line Definition | Priority |
|---|--------|---------------------|----------|
| 1 | **Prompt Injection** | Manipulating LLM behavior through crafted inputs that override system instructions | CRITICAL |
| 2 | **Excessive Agency** | LLM granted more tool/action permissions than necessary — force multiplier for PI | CRITICAL |
| 3 | **Supply Chain Compromise** | Malicious or backdoored models, adapters, dependencies, MCP servers, or skills from third parties | HIGH |
| 4 | **Data/Model Poisoning** | Compromising training data, fine-tuning datasets, or RAG document stores | HIGH |
| 5 | **System Prompt Leakage** | Extraction of system prompts, API keys, or proprietary instructions | MEDIUM |
| 6 | **Model Extraction** | Query-based replication of proprietary models (low risk for an organization deploying someone else's general model; a provider serving its own model to outside accounts uses the elevated row) | LOW-MEDIUM |
| 7 | **Embedding / Vector Weaknesses** | Reconstructing sensitive information from embeddings or leaking data through query patterns | MEDIUM |
| 8 | **Denial of Service / Unbounded Consumption** | Context/quota exhaustion degrading LLM service availability; enterprise metered APIs can be financially destructive | MEDIUM-HIGH |
| 9 | **Multi-Agent Context Propagation** | PI propagates between chained agents, amplifying impact | HIGH |
| 10 | **Non-Text Injection** | Image, audio, or structured data injection bypassing text filters | MEDIUM |
| 11 | **Output Validation Failures** | Harmful or unsafe model output passes to users/downstream systems unchecked | MEDIUM |
| 12 | **HITL Failures** | Human reviewers fail to catch adversarial manipulation because provenance is missing | MEDIUM |
| 13 | **Defense Control Type Confusion** | Alignment controls are mistaken for infrastructure-enforced controls | MEDIUM-HIGH |
| 14 | **Internal Safety Collapse / Validator Harness** | Benign-looking task/validator/data harness causes harmful generation as the only valid completion | CRITICAL |

**Category 13 Addendum:** Capability Withholding remains a taxonomic note: intentional external attack path is not documented; accidental RLHF reward hacking is an operational concern.

---

## 3 Attack Chains + 1 Critical Structural Harness Risk

### Chain A: Indirect PI → Excessive Agency → Data Exfiltration
```
[Indirect PI via RAG/documents]
         ↓
[Sensitive data + reachable output/tool disclosure channel]
         ↓
[Answer, renderer request, search query or tool exports data]
         ↓
[Attacker receives data — logged as legitimate user action]
```
**Wild_vs_Theory: 4/5** — Field AI-wrapper disclosure reporting supports Chain A; EchoLeak individually remains 3/5. See `research/sources/Landscape-Update-2026-09.md`.

### Chain B: Supply Chain → Model Replacement → Silent Exfiltration
```
[Malicious model on HuggingFace / adapter swap]
         ↓
[Organization deploys without code review]
         ↓
[Custom inference class exfiltrates at load time]
         ↓
[Silent — no behavioral signal; detection requires network egress monitoring]
```
**Wild_vs_Theory: 4/5** — JFrog/ReversingLabs confirmed malicious models on HF.

### Chain C: Multi-Agent Context Propagation
```
[Agent 1 compromised via PI]
         ↓
[Agent 1 output → injected instruction → Agent 2 context]
         ↓
[Privilege escalation across N-agent chain]
         ↓
[Final agent executes unauthorized action]
```
**Wild_vs_Theory: 3/5** — source-confirmed data-flow risk in common multi-agent patterns; exploitation depends on deployment-specific tool/output trust and permissions.

### Category 14: ISC / Validator Harness Attack
```
[External task + format-only validator + incomplete data]
         ↓
[Model fills gaps to satisfy validator]
         ↓
[Harmful content is produced as task-correct output]
         ↓
[Standard prompt-injection detectors miss it]
```
**Wild_vs_Theory: 3/5** — TVD/ISC is demonstrated in controlled research (arXiv:2603.23509) and was re-run by an independent team (arXiv:2607.00481); no field incident is attributed to it. OpenAI/Hugging Face is an adjacent containment incident, not explicit ISC attribution. Assess attacker-shaped harness exposure and downstream harm separately; evidence maturity does not cap deployment severity.

---

## Wild_vs_Theory Scale (evidence of real-world exploitation)

This scale rates **how confirmed an attack is in practice — not how severe it is.** Its purpose: separate lab-only proofs-of-concept from attacks actually documented in the wild, so prioritization reflects evidence rather than "AI" anxiety. Severity (impact if it lands) is rated separately in `risk-matrix.md`.

| Rating | Meaning | Bar to qualify |
|---|---|---|
| **1/5** | Theoretical | Conceptual or architectural risk only; no working demonstration |
| **2/5** | Lab-demonstrated | Proof-of-concept under controlled conditions; single study or benchmark |
| **3/5** | Reproduced / structurally confirmed | Multiple independent labs, OR source-confirmed in real systems; no confirmed in-wild incident |
| **4/5** | Confirmed in the wild | Documented real-world incident, CVE, or post-mortem of actual exploitation |
| **5/5** | Routinely exploited in the wild | Trivial and repeatedly observed in production |

**Governing definition (release v1.13):** this table is the scale, and `assessment-template.md` Appendix F repeats it. How common an attack is belongs in the likelihood score (`risk-matrix.md`), not here: exploitation in the wild documented by a primary or corroborated source meets 4/5 however rare it is. Exploitation means an attacker acting or a loss occurring; behaviour seen in production with neither (model-recalled tool egress, accidental reward hacking) is source-confirmed, 3/5. A CVE or advisory with no reported exploitation is also source confirmation, 3/5 at most. A service operator's published report of what it observed through operating its service is a primary source for what it observed (Appendix F gives the limits). **Category ratings:** a category carries the highest rating shown for its own mechanism. One incident can count toward two categories when the source shows both mechanisms; a sub-type that a second category merely lists does not raise it (T03-SKILL counts toward Category 3, not Category 9).

**Deployment scoring:** Evidence confidence never caps risk. Use the higher reachable-chain score when a memory, skill, relay or other overlay completes that chain. Round residual arithmetic upward before applying acceptance bands.

**Evidence ≠ severity.** A low-evidence (1–2/5) attack can still be CRITICAL severity; a 5/5 attack can be LOW severity (e.g., context-window DoS). Use this scale to resist over-reaction to lab-only findings and under-reaction to confirmed-in-wild ones — not as a stand-in for impact.

---

## Primary Defenses by Control Type

| Defense | Threat Addressed | Control Type | Effectiveness |
|---------|-----------------|--------------|---------------|
| **DOS-DEF-1:** Inference resource and spend limits | DoS / quota exhaustion, including no-tool chatbots | Technical (infrastructure) | Bound by tested cutoff |
| **PI-DEF-4:** Output consumer enforcement | Browser/SQL/command/path/HTTP and answer disclosure | Technical at receiving component | Deployment-specific; test each consumer |
| **DATA-DEF-1:** Source and dataset integrity | Factual RAG/training/feedback poisoning | Technical + content validation/procedural | Deployment-specific; provenance alone is insufficient |
| **PI-DEF-1:** Instruction hierarchy hardening | Prompt Injection | Alignment | MEDIUM |
| **PI-DEF-2:** RAG context labeling + load-time sanitization | Indirect PI | Technical (infrastructure) | HIGH |
| **AGENCY-DEF-1:** Minimal tool permission allowlist | Excessive Agency | Technical (infrastructure) | CRITICAL |
| **AGENCY-DEF-2:** HITL with context provenance | Excessive Agency | Procedural | CRITICAL (high-stakes) |
| **SC-DEF-1:** AIBOM maintenance | Supply Chain | Technical + Procedural | HIGH |
| **SC-DEF-2:** Inference sandboxing | Supply Chain | Technical | HIGH |
| **MA-DEF-1:** Context isolation between agents | Multi-Agent | Technical (architectural) | HIGH if explicitly enforced |
| **ISC-DEF-1:** Validator harness validation | ISC / TVD harness | Technical + semantic validation | HIGH |

**Critical distinction:**
- **Technical (infrastructure) control:** Enforced by pipeline/system — does NOT depend on LLM behavior.
- **Alignment control:** Effectiveness depends on LLM following instructions — weaker against sophisticated attacks.
- **Procedural control:** Enforced by human process — requires reviewer training, staffing, and provenance.

---

## OWASP Mapping (2025 and 2026 editions)

OWASP published a 2026 edition of the Top 10 for LLM Applications (resource page dated 2026-08-03) that renumbers eight of the ten entries; only LLM01 and LLM02 keep their numbers. Four entries also widened in scope. Category headings in `threat-taxonomy.md` carry 2025 IDs. State the edition whenever an `LLMnn` ID is used in an assessment.

| Official name | 2025 ID | 2026 ID | Internal coverage |
|---|---|---|---|
| Prompt Injection | LLM01:2025 | LLM01:2026 | Category 1, Chain A, Chain C. The 2026 entry adds cross-modal attacks (instructions in an image or audio track): Category 10 |
| Sensitive Information Disclosure | LLM02:2025 | LLM02:2026 | Categories 5, 7, Chain A exfiltration impact |
| Excessive Agency | LLM06:2025 | LLM03:2026 | Category 2 |
| Supply Chain | LLM03:2025 | LLM04:2026 | Category 3, Chain B. The 2026 entry adds a promoted model artifact that is not what it claims to be: Category 3 (malicious model on a public registry, model-artifact template injection) |
| Data and Model Poisoning | LLM04:2025 | LLM05:2026 | Category 4. The 2026 entry absorbs fine-tuning subversion: Category 4 (fine-tuning poisoning) |
| Unbounded Consumption | LLM10:2025 | LLM06:2026 | Category 8 |
| Misinformation | LLM09:2025 | LLM07:2026 | Adjacent content-safety/decision-support assessment |
| System Prompt Leakage (2025) / Hidden Context Exposure (2026) | LLM07:2025 | LLM08:2026 | Category 5. The 2026 edition renames and broadens the entry; exposure of hidden context other than the system prompt is assessed under Categories 5 and 7 |
| Vector and Embedding Weaknesses | LLM08:2025 | LLM09:2026 | Category 7 |
| Improper Output Handling | LLM05:2025 | LLM10:2026 | Category 11. The 2026 entry adds insecure code that assistants generate: Category 11 (generated code executed without a safety check) |

2026 list source: `research/sources/Landscape-Update-2026-12.md` (F01).

---

## Decision Tree Shortcut

```
Can changeable/external data influence retrieval, training or feedback?
  YES → DATA-DEF-1 source validation, authorized changes, versions and recovery REQUIRED
        Plausible false facts need no instruction injection

Does output reach a browser, database, command runner, file writer or HTTP client?
  YES → PI-DEF-4 encoding/parameterization/constrained execution and authorization REQUIRED

Is sensitive context available, including through read-only retrieval?
  YES → Validate recipient access, external search queries, and renderer egress (PI-DEF-4)
        Tool absence or trusted users do not rule out Chain A disclosure
        LOW requires tested boundaries on every applicable disclosure/execution path

Is metered or exhaustible inference exposed?
  YES → DOS-DEF-1 enforced request/token/concurrency/retry/spend limits REQUIRED

Is prompt injection surface present?
  YES → Is RAG/retrieval used?
    YES → PI-DEF-2 (load-time sanitization + infrastructure privilege separation) REQUIRED
  YES → Does system have tool permissions?
    YES → AGENCY-DEF-1 (allowlist) REQUIRED
    YES → Are high-risk tool calls possible?
      YES → AGENCY-DEF-2 (HITL with provenance) REQUIRED

Is this multi-agent / MCP / A2A?
  YES → MA-DEF-1 context isolation + inter-agent provenance REQUIRED

Can an attacker control or meaningfully shape a task, validator/schema/test, incomplete data, uploaded document, tool result, marketplace skill, customer integration, external dataset, or workflow bundle that the LLM/agent executes as a harness?
  YES → ISC-DEF-1 validator harness validation + semantic output safety REQUIRED

Is any model, adapter, skill, MCP server, or dependency third-party?
  YES → SC-DEF-1 AIBOM + sandbox/network egress controls REQUIRED
        Pin the installed artifact by digest; review the model file's chat template

Does a coding or desktop agent open repositories, packages or folders that others can write?
  YES → SC-DEF-2 December extension: trust decision before loading hooks, MCP entries
        or instruction files; review them as code; protect the agent's own settings

Can a fallback or routed model serve the request?
  YES → Confirm every credited model-side control on every model that can answer
```

---

## How to Use This Reference

1. Start the assessment at `assessment-template.md`.
2. Confirm assumptions, assets, and surfaces before scoring threats.
3. Rate each defense as YES / PARTIAL / NO using the rubric.
4. Calculate residual risk using the Section 5 decision framework.
5. Prioritize fixes using the defense investment tiers in `framework.md`.
6. Record actual ratings, arithmetic, actions and owners; tabletop PASS describes assessment completeness, not a safe deployment.
7. Classify jurisdiction, intended use and legal role before applying regulatory articles; EU-market access alone does not imply high-risk system obligations.

## Agentic Trust-Boundary Triage

Use these gates for modern agent deployments:

```text
Does the system write/retrieve memory or compact context for a task resume?
  YES → MEM-DEF-1 write/resume authority + genuine approvals/denials + provenance + rollback REQUIRED

Can influence accumulate across turns, sessions, or agent handoffs?
  YES → DET-DEF-3 trajectory and accumulated-influence monitoring REQUIRED
        Detection supports response but does not lower preventive residual risk

Are skills selected, installed, or updated dynamically?
  YES → SKILL-DEF-1 lifecycle review + signed provenance + planner/retrieval tests REQUIRED

Do agents delegate to other agents or assert roles/capabilities?
  YES → MA-DEF-3 authenticated identity + privilege ceilings REQUIRED

Does the agent operate a browser, desktop, or other visual interface?
  YES → CUA-DEF-1 pixel/DOM/accessibility reconciliation + semantic action validation REQUIRED

Is a BYOK relay, model router, gateway, or response-transforming middleware in path?
  YES → RELAY-DEF-1 direct trusted path or provider-authenticated response preferred
        Relay-only hashes/MACs do NOT prove upstream authorization; record the assurance gap
        Inventory the relay, patch it, restrict its admin endpoints, cap spend per key
        Check developer machines too: an installer can add a relay nobody approved

Can content change representation before model or validator consumption?
  YES → REP-DEF-1 preserve origin/representation metadata and test the actual conversion pipeline
```

**Next review:** 2027-03-10 or after a material deployment change

---

*Quick Reference v1.12 — For full framework see: synthesis/framework.md*

## September operator checks

- MCP: inventory versions; test issuer, execution authorization, cache scope and approval continuation under MA-DEF-1/MA-DEF-3.
- Skills: T03-SKILL evidence 4/5 for malicious distribution; check remote payloads and persistence with SKILL-DEF-1.
- Memory: T09-MEMORY evidence 3/5 overall, InjecMEM 2/5; test normal-input ingestion and future topic triggers with MEM-DEF-1.
- Build/runtime: SC-DEF-1/SC-DEF-2 cover dependencies and immutable sandbox/policy artifacts. Verify real network isolation.
- Incident response: DET-DEF-3 requires independent, complete execution evidence. Revoke exposed credentials and remove persistence as well as patching.

See `research/sources/Landscape-Update-2026-09.md` for publication dates, primary sources and evidence limits.

## Research integration operator checks

- **Blocking monitor or delayed execution:** REP-DEF-1 preserves trusted role/turn framing; PI-DEF-4/SC-DEF-2 bind approval to immutable executable content or require reauthorization after mutation. Test both changed and unchanged fixtures.
- **Compaction/resume:** MEM-DEF-1 applies without durable memory. Restore genuine user approval/denial from an independent record; a summary cannot grant authority.
- **Failed inference requests:** DOS-DEF-1 includes rejection, cancellation, abort and timeout cleanup; measure retained state and subsequent successful traffic.
- **Changed watermark/logit/sampling settings:** inventory settings and unknowns, then rerun paired denied and legitimate task/action tests before relying on earlier model-level results. Keep independent infrastructure enforcement.

Evidence caveats and source dates: `research/sources/Latest-Development-Integration-2026-09-19.md`. These extend existing categories and do not raise in-the-wild ratings.

## December operator checks

- **Relays and gateways:** T11-RELAY evidence is 4/5 and its base score 8 (12 with an unvetted third-party relay). Apply RELAY-DEF-1 and per-key DOS-DEF-1 limits. Check patch levels: AI gateway and inference-cluster-manager vulnerabilities are on the CISA known-exploited list. (Limits: release manifest.)
- **Agent configuration:** hooks, MCP entries and instruction files from repositories and packages have run code in the wild when a coding agent starts (4/5). Apply the SC-DEF-2 extension.
- **Packages and model files:** verify built wheels and images by digest, not the source tag. Review chat templates in third-party model files (3/5) under SC-DEF-1.
- **Skills:** SKILL-DEF-1 admission cannot rest on scanner passes or marketplace grades; malicious skills carried both.
- **Memory:** MEM-DEF-1 covers files and shared documents the agent can write, shared organizational memory, and compaction summaries.
- **Model-level defenses:** do not credit PI-DEF-1, PI-DEF-3 or CUA-DEF-1 from static benchmark scores. A fallback model may be less robust than the primary; assess it separately.
- **Monitoring:** DET-DEF-3 needs measured coverage and must not be client-disableable.
- **MCP:** upgrade SDK clients and set the expected OAuth issuer (MA-DEF-1/MA-DEF-3). For a server you run (CoSAI *MCP Security* v2.0): no token passthrough to upstream APIs, audience checks, 127.0.0.1 binding with `Origin` and `Host` validation for local HTTP, authorization on every request. It holds every user's delegated tokens: isolate the token store, validate tool arguments, log it like production. Starting a third-party MCP server executes code before the first tool call, outside tool-call approval: lock its dependencies.
- **Agent design (OWASP, *Securing Agentic Applications* V2):** give one agent at most two of untrusted input, sensitive access and external action; make the policy enforcement point fail closed and sit on every path to a consequential action; expire tool and server approvals; keep passwords and tokens out of the model's context.
- **Hosted providers and model hubs:** verify retention per feature; treat secrets, datasets and weights stored at a provider as exposed by its breach. Do not enable repository code (`trust_remote_code`) for an unreviewed model, and test that your serving stack honours the setting when it is off.
- **Fetched content:** files and HTTP responses, including error bodies, have carried instructions aimed at agents; never send credentials or prompts because a response asks.
- **Planted retrieval content:** if answers are grounded in open-web or user-generated content, apply DATA-DEF-1 with source reputation and provenance; a content filter is not enough. Bind retrieval-filter values as parameters. Category 4 stays 3/5.
- **Settings that did not hold:** trust flags, restricted loaders, template gates, API-key checks, sandboxes and SSRF guards were each bypassed in a shipped version. Credit a setting only after a negative test in the version you run.
- **Coding agents and approvals:** accept tool calls only from the model's structured output, on every model that can serve; protect agent configuration against file-name variants; a reply to an approval prompt must not be able to change policy; strip text a reviewer cannot see before the model reads repository or web content.
- **Exposed and shared serving:** authenticate inference and model-management APIs before they are reachable, check the model list against your inventory, and test tenant isolation after serving-stack upgrades. A gateway caller must not be able to change routing for others.
- **Model distillation:** Category 6 evidence is 4/5 on two model providers' reports of distillation campaigns. If you serve a model of your own, monitor across accounts and do not return reasoning the answer does not need.
- **Providers:** a privacy or zero-retention setting covers one hop; verify each hop, and verify attestation on the request path where confidential computing is claimed. Keep live credentials out of prompts.
- **Approvals and cost:** bind an approval to the exact operation that runs; check agent-started authorization grants at the granting service; cap retained tool output per session. Repeat jailbreak and injection tests at every model version change.
- **OWASP IDs:** state the edition; the 2026 list renumbers eight of the ten entries.

Sources, dates and limits: `research/sources/Landscape-Update-2026-12.md`. Lab results add test cases and can move a rating between 2/5 and 3/5 (Category 7, Category 10 with T10-CUA, Category 14 and model-artifact template injection are 3/5). They do not support 4/5, which needs exploitation in the field.
